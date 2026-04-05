from ultralytics import YOLO
import cv2
import os

# Load model
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(BASE_DIR, "best.pt")

if not os.path.exists(model_path):
    print("Model not found!")
    exit()

model = YOLO(model_path)

# Input image path
img_path = input("Enter image path: ")

if not os.path.exists(img_path):
    print("Image not found!")
    exit()

results = model(img_path, conf=0.7)
result_img = results[0].plot()

cv2.imshow("Image Detection", result_img)
cv2.waitKey(0)
cv2.destroyAllWindows()