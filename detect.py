import cv2
from ultralytics import YOLO

# load model
model = YOLO("yolov8n.pt")

# open webcam
cap = cv2.VideoCapture(0)

# store latest detections
latest_detections = []

def generate_frames():
    global latest_detections

    while True:
        ret, frame = cap.read()

        if not ret:
            break

        results = model(frame, verbose=False)

        labels = []

        if results[0].boxes is not None:
            for cls in results[0].boxes.cls:
                labels.append(model.names[int(cls)])

        latest_detections = list(set(labels))

        annotated_frame = results[0].plot()

        ret, buffer = cv2.imencode('.jpg', annotated_frame)
        frame = buffer.tobytes()

        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')


def get_detections():
    return latest_detections