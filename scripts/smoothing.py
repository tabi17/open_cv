from collections import deque


class MovingAverage:

    def __init__(self, window_size=5):

        self.window_size = window_size
        self.values = deque(maxlen=window_size)

    def update(self, value):

        self.values.append(value)
        return sum(self.values) / len(self.values)