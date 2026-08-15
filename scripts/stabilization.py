import cv2
import numpy as np


class CameraMotionEstimator:

    def __init__(self, max_corners=100):

        self.max_corners = max_corners
        self.previous_gray = None
        self.previous_points = None

    def estimate_shift(self, frame):

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        if self.previous_gray is None or self.previous_points is None or len(self.previous_points) < 10:

            self.previous_gray = gray
            self.previous_points = cv2.goodFeaturesToTrack(
                gray,
                maxCorners=self.max_corners,
                qualityLevel=0.01,
                minDistance=30
            )
            return 0.0, 0.0

        new_points, status, _ = cv2.calcOpticalFlowPyrLK(
            self.previous_gray,
            gray,
            self.previous_points,
            None
        )

        good_old = self.previous_points[status == 1]
        good_new = new_points[status == 1]

        if len(good_old) < 5:

            self.previous_gray = gray
            self.previous_points = cv2.goodFeaturesToTrack(
                gray,
                maxCorners=self.max_corners,
                qualityLevel=0.01,
                minDistance=30
            )
            return 0.0, 0.0

        shift = np.median(good_new - good_old, axis=0)

        self.previous_gray = gray
        self.previous_points = good_new.reshape(-1, 1, 2)

        return float(shift[0]), float(shift[1])