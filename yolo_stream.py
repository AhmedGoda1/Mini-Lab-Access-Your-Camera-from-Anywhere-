import cv2
from ultralytics import YOLO
import os

STREAM_URL = "http://127.0.0.1:5000/video_feed"

model = YOLO("yolov8n.pt")
cap = cv2.VideoCapture(STREAM_URL)

if not cap.isOpened():
    print("Error: Could not open stream.")
    exit()

print("Stream opened. Running YOLO detection...")

person_count = 0

while True:
    ret, frame = cap.read()
    if not ret:
        print("Error: Could not read frame.")
        break

    results = model(frame)
    annotated_frame = results[0].plot()

    # Print detected object names
    for result in results:
        for box in result.boxes:
            class_id = int(box.cls[0])
            label = model.names[class_id]
            print(f"Detected: {label}")

            # Bonus: save frame when person is detected
            if label == "person":
                person_count += 1
                filename = f"person_detected_{person_count:02d}.jpg"
                cv2.imwrite(filename, frame)
                print(f"Saved: {filename}")

    cv2.imshow("YOLO Home Monitoring", annotated_frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()