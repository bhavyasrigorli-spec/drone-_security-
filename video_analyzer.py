
import cv2
import tempfile
import os

def extract_frames(uploaded_video):

    frames = []

    # Save uploaded video temporarily
    temp = tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".mp4"
    )

    try:
        temp.write(uploaded_video.getvalue())
        temp.close()

        # Open video using OpenCV
        cap = cv2.VideoCapture(temp.name)

        frame_count = 0

        while cap.isOpened():

            success, frame = cap.read()

            if not success:
                break

            # Extract one frame every 30 frames
            if frame_count % 30 == 0:

                frame = cv2.cvtColor(
                    frame,
                    cv2.COLOR_BGR2RGB
                )

                frames.append(frame)

                if len(frames) >= 5:
                    break

            frame_count += 1

        cap.release()

    finally:
        if not temp.closed:
            temp.close()

        if os.path.exists(temp.name):
            os.remove(temp.name)

    return frames
