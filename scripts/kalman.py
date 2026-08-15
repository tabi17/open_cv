import cv2
import numpy as np


class PositionKalmanFilter:

    def __init__(self):

        self.kalman = cv2.KalmanFilter(4, 2)

        self.kalman.measurementMatrix = np.array([
            [1, 0, 0, 0],
            [0, 1, 0, 0]
        ], np.float32)

        self.kalman.transitionMatrix = np.array([
            [1, 0, 1, 0],
            [0, 1, 0, 1],
            [0, 0, 1, 0],
            [0, 0, 0, 1]
        ], np.float32)

        self.kalman.processNoiseCov = np.eye(4, dtype=np.float32) * 0.03
        self.kalman.measurementNoiseCov = np.eye(2, dtype=np.float32) * 0.5

        self.initialized = False

    def correct(self, cx, cy):

        measurement = np.array([[np.float32(cx)], [np.float32(cy)]])

        if not self.initialized:
            self.kalman.statePre = np.array([[cx], [cy], [0], [0]], np.float32)
            self.kalman.statePost = np.array([[cx], [cy], [0], [0]], np.float32)
            self.initialized = True

        self.kalman.correct(measurement)

    def predict(self):

        state = self.kalman.predict()

        smooth_x = int(state[0, 0])
        smooth_y = int(state[1, 0])
        velocity_x = float(state[2, 0])
        velocity_y = float(state[3, 0])

        return smooth_x, smooth_y, velocity_x, velocity_y

    def reset(self):
        self.initialized = False

    def shift(self, dx, dy):

        if self.initialized:
            self.kalman.statePost[0][0] += dx
            self.kalman.statePost[1][0] += dy
            self.kalman.statePre[0][0] += dx
            self.kalman.statePre[1][0] += dy