import argparse
import os

import cv2
from ultralytics import YOLO

parser = argparse.ArgumentParser(description="Find drones in a video and save a copy with boxes drawn on it.")
parser.add_argument("video", nargs="?", default="drone.mp4", help="video to check (default: drone.mp4)")
parser.add_argument("--output", default="output.mp4", help="where to save the result (default: output.mp4)")
parser.add_argument("--model", default="yolov8n_trained.pt", help="trained YOLO model file")
args = parser.parse_args()

if not os.path.exists(args.video):
    raise SystemExit(f"Error: {args.video} does not exist.")

model = YOLO(args.model)

cap = cv2.VideoCapture(args.video)
if not cap.isOpened():
    raise SystemExit(f"Error: could not open {args.video}")

width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps = cap.get(cv2.CAP_PROP_FPS)
out = cv2.VideoWriter(args.output, cv2.VideoWriter_fourcc(*"mp4v"), fps, (width, height))

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    for result in model(frame):
        for box in result.boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            label = result.names.get(int(box.cls[0]), "object")
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
            cv2.putText(frame, f"{label} {float(box.conf[0]):.2f}", (x1, y1 - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)

    out.write(frame)
    cv2.imshow("Drone detection (press q to stop)", frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
out.release()
cv2.destroyAllWindows()
print(f"Saved to {args.output}")
