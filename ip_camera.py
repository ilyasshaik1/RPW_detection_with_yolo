from ultralytics import YOLO
import cv2
import torch
import os

# Load model
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(BASE_DIR, "best.pt")

if not os.path.exists(model_path):
    print("Model not found!")
    exit()

model = YOLO(model_path)

device = 0 if torch.cuda.is_available() else "cpu"
print("Using:", "GPU" if device == 0 else "CPU")

# Enter IP camera URL
ip_url = input("Enter IP Camera URL: ")

cap = cv2.VideoCapture(ip_url)

if not cap.isOpened():
    print("Failed to connect to IP camera")
    exit()

while True:
    ret, frame = cap.read()
    if not ret:
        break

    results = model(frame, conf=0.7, imgsz=416, device=device)
    frame = results[0].plot()

    cv2.imshow("IP Camera Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()