
import cv2
from object_detector import detect_objects


def connect_drone_stream(stream_url):

    cap = cv2.VideoCapture(stream_url)

    if not cap.isOpened():
        cap.release()
        return None

    return cap


def read_drone_frame(cap):

    success, frame = cap.read()

    if not success:
        return None, []

    # Run YOLO on the incoming frame
    annotated_frame, detected_objects = detect_objects(frame)

    return annotated_frame, detected_objects


def disconnect_drone_stream(cap):

    if cap is not None:
        cap.release()
