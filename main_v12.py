import cv2
import numpy as np
import time

from scripts.stabilization import CameraMotionEstimator
# from scripts.tracker import CentroidTracker
from scripts.kalman import PositionKalmanFilter
from scripts.processing import preprocess_frame, build_color_mask, find_largest_object, find_circular_object
from scripts.motion import MotionTracker
from scripts import overlay


def nothing(x):
    pass


# cap = cv2.VideoCapture(0)
cap = cv2.VideoCapture(r"rgb.avi")


cv2.namedWindow("HSV Controls")

cv2.createTrackbar("H Min", "HSV Controls", 170, 179, nothing)
cv2.createTrackbar("H Max", "HSV Controls", 179, 179, nothing)

cv2.createTrackbar("S Min", "HSV Controls", 100, 255, nothing)
cv2.createTrackbar("S Max", "HSV Controls", 255, 255, nothing)

cv2.createTrackbar("V Min", "HSV Controls", 80, 255, nothing)
cv2.createTrackbar("V Max", "HSV Controls", 255, 255, nothing)

motion_tracker = MotionTracker()

fps = 0
previous_frame_time = time.time()

position_filter = PositionKalmanFilter()
# centroid_tracker = CentroidTracker()

missed_frames = 0
max_missed_frames = 10
max_jump_distance = 150

motion_estimator = CameraMotionEstimator()

while True:

    ret, frame = cap.read()

    if not ret:
        break

    # frame = cv2.flip(frame, 1)

    #
    shift_x, shift_y = motion_estimator.estimate_shift(frame)

    if motion_tracker.previous_center is not None:
        px, py = motion_tracker.previous_center
        motion_tracker.previous_center = (px + shift_x, py + shift_y)

    motion_tracker.trail = [
        (int(x + shift_x), int(y + shift_y))
        for (x, y) in motion_tracker.trail
    ]

    position_filter.shift(shift_x, shift_y)

    #



    current_time = time.time()

    dt = current_time - previous_frame_time

    if dt > 0:
        current_fps = 1 / dt
        fps = 0.9 * fps + 0.1 * current_fps

    previous_frame_time = current_time

    h_min = cv2.getTrackbarPos("H Min", "HSV Controls")
    h_max = cv2.getTrackbarPos("H Max", "HSV Controls")

    s_min = cv2.getTrackbarPos("S Min", "HSV Controls")
    s_max = cv2.getTrackbarPos("S Max", "HSV Controls")

    v_min = cv2.getTrackbarPos("V Min", "HSV Controls")
    v_max = cv2.getTrackbarPos("V Max", "HSV Controls")

    lower = (h_min, s_min, v_min)
    upper = (h_max, s_max, v_max)

    hsv = preprocess_frame(frame)
    mask = build_color_mask(hsv, lower, upper)


    largest_contour, largest_area = find_circular_object(mask)

    detected_position = None

    if largest_contour is not None:

        x, y, w, h = cv2.boundingRect(largest_contour)

        cx = x + w // 2
        cy = y + h // 2

        detected_position = (cx, cy)

        if motion_tracker.previous_center is not None:

            previous_cx, previous_cy = motion_tracker.previous_center
            jump_distance = np.hypot(cx - previous_cx, cy - previous_cy)

            if jump_distance > max_jump_distance:
                detected_position = None

    if detected_position is not None:

        missed_frames = 0

        cx, cy = detected_position

        position_filter.correct(cx, cy)
        smooth_cx, smooth_cy, vx, vy = position_filter.predict()

        speed, direction = motion_tracker.update(smooth_cx, smooth_cy, current_time)

        overlay.draw_bounding_box(frame, x, y, w, h)
        overlay.draw_center(frame, smooth_cx, smooth_cy)
        overlay.draw_trail(frame, motion_tracker.trail)
        overlay.draw_object_info(frame, x, y, h, largest_area, speed, direction)

    else:

        missed_frames += 1

        if missed_frames <= max_missed_frames and position_filter.initialized:

            predicted_x, predicted_y, vx, vy = position_filter.predict()

            speed, direction = motion_tracker.update(predicted_x, predicted_y, current_time)

            overlay.draw_center(frame, predicted_x, predicted_y)
            overlay.draw_trail(frame, motion_tracker.trail)

        else:
            motion_tracker.reset()
            position_filter.reset()



    overlay.draw_fps(frame, fps)
    overlay.draw_total_distance(frame, motion_tracker.total_distance)

    cv2.imshow("Tracking", frame)
    cv2.imshow("Mask", mask)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break


cap.release()
cv2.destroyAllWindows()
