from ultralytics import YOLO

BALL_CLASS_ID = 32   # COCO "sports ball"


class YoloBallTracker:

    def __init__(self, model_path="yolov8n.pt", confidence=0.3):

        self.model = YOLO(model_path)
        self.confidence = confidence

    def track(self, frame):

        results = self.model.track(
            frame,
            persist=True,
            tracker="bytetrack.yaml",
            conf=self.confidence,
            classes=[BALL_CLASS_ID],
            verbose=False
        )

        detections = []

        boxes = results[0].boxes

        if boxes.id is None:
            return detections

        for box, track_id in zip(boxes.xyxy, boxes.id):

            x1, y1, x2, y2 = box.tolist()

            detections.append({
                "id": int(track_id),
                "x1": int(x1),
                "y1": int(y1),
                "x2": int(x2),
                "y2": int(y2)
            })

        return detections