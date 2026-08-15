import cv2
import numpy as np


class TopDownMap:

    def __init__(self, width=600, height=600, scale=40):

        self.width = width
        self.height = height
        self.scale = scale

        self.origin = (width // 2, height - 50)

        self.trajectory = []

    def world_to_pixel(self, ground_x, ground_z):

        px = int(self.origin[0] + ground_x * self.scale)
        py = int(self.origin[1] - ground_z * self.scale)

        return px, py

    def draw_frame(self, ball_ground_x=None, ball_ground_z=None):

        canvas = np.ones((self.height, self.width, 3), dtype=np.uint8) * 255

        camera_px, camera_py = self.origin

        cv2.circle(canvas, (camera_px, camera_py), 8, (0, 0, 0), -1)
        cv2.putText(canvas, "Camera", (camera_px + 10, camera_py),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 1)

        if ball_ground_x is not None and ball_ground_z is not None:
            self.trajectory.append((ball_ground_x, ball_ground_z))

        for i in range(1, len(self.trajectory)):
            p1 = self.world_to_pixel(*self.trajectory[i - 1])
            p2 = self.world_to_pixel(*self.trajectory[i])
            cv2.line(canvas, p1, p2, (255, 0, 255), 2)

        if self.trajectory:
            ball_px, ball_py = self.world_to_pixel(*self.trajectory[-1])
            cv2.circle(canvas, (ball_px, ball_py), 6, (0, 0, 255), -1)

        return canvas