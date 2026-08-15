import numpy as np


class MotionTracker:

    def __init__(self, trail_length=300):

        self.previous_center = None
        self.previous_time = None

        self.trail = []
        self.trail_length = trail_length

        self.total_distance = 0

    def update(self, cx, cy, current_time):

        speed = 0
        direction = "STOPPED"

        if self.previous_center is not None:

            previous_cx, previous_cy = self.previous_center

            dx = cx - previous_cx
            dy = cy - previous_cy

            distance = np.hypot(
                dx,
                dy
            )

            self.total_distance += distance

            if self.previous_time is not None:

                movement_dt = current_time - self.previous_time

                if movement_dt > 0:
                    speed = distance / movement_dt

            if abs(dx) < 3 and abs(dy) < 3:
                direction = "STOPPED"

            elif abs(dx) > abs(dy):

                if dx > 0:
                    direction = "RIGHT"
                else:
                    direction = "LEFT"

            else:

                if dy > 0:
                    direction = "DOWN"
                else:
                    direction = "UP"

        self.previous_center = (cx, cy)
        self.previous_time = current_time

        self.trail.append((cx, cy))
        self.trail = self.trail[-self.trail_length:]

        return speed, direction

    def reset(self):
        self.previous_center = None
        self.previous_time = None
        self.trail = []
