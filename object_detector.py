
from ultralytics import YOLO
import cv2

# Load the YOLO model
model = YOLO("yolov8n.pt")


def detect_objects(frame):

    # Run object detection
    results = model(frame, verbose=False)

    result = results[0]

    # Draw bounding boxes around detected objects
    annotated_frame = result.plot()

    # Convert image from BGR to RGB
    annotated_frame = cv2.cvtColor(
        annotated_frame,
        cv2.COLOR_BGR2RGB
    )

    detected_objects = []

    for box in result.boxes:

        class_id = int(box.cls[0])
        confidence = float(box.conf[0])

        object_name = result.names[class_id]

        detected_objects.append({
            "object": object_name,
            "confidence": round(confidence * 100, 2)
        })

    return annotated_frame, detected_objects
