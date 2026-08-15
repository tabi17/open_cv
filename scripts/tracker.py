import numpy as np


class CentroidTracker:

    def __init__(self, max_distance=60, max_disappeared=15):

        self.next_id = 0
        self.objects = {}
        self.disappeared = {}

        self.max_distance = max_distance
        self.max_disappeared = max_disappeared

    def update(self, centroids):

        if len(centroids) == 0:

            for object_id in list(self.disappeared.keys()):
                self.disappeared[object_id] += 1
                if self.disappeared[object_id] > self.max_disappeared:
                    del self.objects[object_id]
                    del self.disappeared[object_id]

            return self.objects

        if len(self.objects) == 0:

            for centroid in centroids:
                self.objects[self.next_id] = centroid
                self.disappeared[self.next_id] = 0
                self.next_id += 1

            return self.objects

        object_ids = list(self.objects.keys())
        object_centroids = list(self.objects.values())

        distance_matrix = np.linalg.norm(
            np.array(object_centroids)[:, None] - np.array(centroids)[None, :],
            axis=2
        )

        used_rows = set()
        used_cols = set()

        rows = distance_matrix.min(axis=1).argsort()

        for row in rows:

            col = distance_matrix[row].argmin()

            if row in used_rows or col in used_cols:
                continue

            if distance_matrix[row][col] > self.max_distance:
                continue

            object_id = object_ids[row]
            self.objects[object_id] = centroids[col]
            self.disappeared[object_id] = 0

            used_rows.add(row)
            used_cols.add(col)

        unused_cols = set(range(len(centroids))) - used_cols

        for col in unused_cols:
            self.objects[self.next_id] = centroids[col]
            self.disappeared[self.next_id] = 0
            self.next_id += 1

        return self.objects