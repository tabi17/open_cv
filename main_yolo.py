import cv2
import time

from scripts.topdown import camera_to_ground
from scripts.topdown_map import TopDownMap
from scripts.camera_config import CAMERA_HEIGHT_M, CAMERA_TILT_DEG
import datetime
import pandas as pd
from scripts.distance import estimate_position
from scripts.smoothing import MovingAverage
from scripts.camera_config import get_scaled_intrinsics, BALL_DIAMETER_M
from scripts.stabilization import CameraMotionEstimator
from scripts.yolo_tracker import YoloBallTracker
from scripts.motion import MotionTracker
from scripts.kalman import PositionKalmanFilter
from scripts import overlay

cap = cv2.VideoCapture(r"rgb.avi")

frame_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
frame_height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

fx, fy, cx, cy = get_scaled_intrinsics(frame_width, frame_height)

diameter_average = MovingAverage(window_size=5)

yolo_tracker = YoloBallTracker()

motion_trackers = {}
position_filters = {}

fps = 0
previous_frame_time = time.time()

motion_estimator = CameraMotionEstimator()


last_export_time = 0
export_interval = 0.1

exported_rows = []




topdown_map = TopDownMap()

topdown_writer = cv2.VideoWriter(
    "topdown_map.avi",
    cv2.VideoWriter_fourcc(*"XVID"),
    20,
    (topdown_map.width, topdown_map.height)
)

while True:

    ret, frame = cap.read()

    if not ret:
        break


    current_time = time.time()
    video_time = cap.get(cv2.CAP_PROP_POS_MSEC) / 1000

    dt = current_time - previous_frame_time

    if dt > 0:
        current_fps = 1 / dt
        fps = 0.9 * fps + 0.1 * current_fps

    previous_frame_time = current_time

    #pins
    shift_x, shift_y = motion_estimator.estimate_shift(frame)

    for track_id in motion_trackers:

        motion_tracker = motion_trackers[track_id]
        position_filter = position_filters[track_id]

        if motion_tracker.previous_center is not None:
            px, py = motion_tracker.previous_center
            motion_tracker.previous_center = (px + shift_x, py + shift_y)

        motion_tracker.trail = [
            (int(x + shift_x), int(y + shift_y))
            for (x, y) in motion_tracker.trail
        ]

        position_filter.shift(shift_x, shift_y)



    detections = yolo_tracker.track(frame)

    active_ids = set()

    for detection in detections:

        track_id = detection["id"]
        active_ids.add(track_id)

        x1, y1, x2, y2 = detection["x1"], detection["y1"], detection["x2"], detection["y2"]

        cx = (x1 + x2) // 2
        cy = (y1 + y2) // 2

        pixel_diameter = ((x2 - x1) + (y2 - y1)) / 2
        smoothed_diameter = diameter_average.update(pixel_diameter)


        if track_id not in motion_trackers:
            motion_trackers[track_id] = MotionTracker()
            position_filters[track_id] = PositionKalmanFilter()

        motion_tracker = motion_trackers[track_id]
        position_filter = position_filters[track_id]

        position_filter.correct(cx, cy)
        smooth_cx, smooth_cy, vx, vy = position_filter.predict()

        position = estimate_position(
            smooth_cx,
            smooth_cy,
            smoothed_diameter,
            fx, fy, cx, cy,
            BALL_DIAMETER_M
        )

        if position is not None:
            pos_x, pos_y, pos_z = position
            ground_x, ground_z, height_above_ground = camera_to_ground(
                pos_x, pos_y, pos_z, CAMERA_HEIGHT_M, CAMERA_TILT_DEG
            )
        else:
            ground_x, ground_z, height_above_ground = None, None, None


        speed, direction = motion_tracker.update(smooth_cx, smooth_cy, current_time)

        overlay.draw_bounding_box(frame, x1, y1, x2 - x1, y2 - y1)
        overlay.draw_center(frame, smooth_cx, smooth_cy)
        overlay.draw_trail(frame, motion_tracker.trail)

        cv2.putText(frame, f"ID {track_id}", (x1, y1 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)


        if position is not None and current_time - last_export_time >= export_interval:
            last_export_time = current_time

            pos_x, pos_y, pos_z = position

            exported_rows.append({
                "time": video_time,
                "track_id": track_id,
                "x": round(pos_x * 100,4),
                "y": round(pos_y * 100,4),
                "z": round(pos_z,3),
                "distance": round(pos_z,3),
                "ground_x": round(ground_x * 100,4),
                "ground_z": round(ground_z,3)
            })

            topdown_frame = topdown_map.draw_frame(ground_x, ground_z)
            topdown_writer.write(topdown_frame)
            cv2.imshow("Top-Down Map", topdown_frame)






    for track_id in list(motion_trackers.keys()):
        if track_id not in active_ids:
            del motion_trackers[track_id]
            del position_filters[track_id]

    overlay.draw_fps(frame, fps)

    cv2.imshow("Tracking", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

topdown_writer.release()

dataframe = pd.DataFrame(exported_rows)
filename = f"ball_position_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
dataframe.to_excel(filename, index=False)


cap.release()
cv2.destroyAllWindows()