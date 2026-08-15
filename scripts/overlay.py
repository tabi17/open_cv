import cv2


def draw_bounding_box(frame, x, y, w, h):

    cv2.rectangle(
        frame,
        (x, y),
        (x + w, y + h),
        (0, 255, 0),
        2
    )


def draw_center(frame, cx, cy):

    cv2.circle(
        frame,
        (cx, cy),
        6,
        (255, 0, 0),
        -1
    )


def draw_trail(frame, trail):

    for i in range(1, len(trail)):

        cv2.line(
            frame,
            trail[i - 1],
            trail[i],
            (255, 0, 255),
            2
        )


def draw_object_info(frame, x, y, h, area, speed, direction):

    cv2.putText(
        frame,
        f"Area: {int(area)}",
        (x, y - 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (0, 255, 0),
        2
    )

    cv2.putText(
        frame,
        f"Speed: {speed:.1f} px/s",
        (x, y - 15),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (0, 255, 255),
        2
    )

    cv2.putText(
        frame,
        f"Direction: {direction}",
        (x, y + h + 25),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (255, 255, 255),
        2
    )


def draw_fps(frame, fps):

    cv2.putText(
        frame,
        f"FPS: {fps:.1f}",
        (20, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 0),
        2
    )


def draw_total_distance(frame, distance):

    cv2.putText(
        frame,
        f"Distance: {distance:.0f} px",
        (20, 60),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (255, 255, 255),
        2
    )
