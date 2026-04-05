# 🐛 RPW Detection using YOLOv8

A real-time **Red Palm Weevil (RPW) Detection System** built using **YOLOv8**, capable of detecting RPW from:
- 📷 Webcam
- 🌐 IP Camera
- 🖼️ Images

---

## 🚀 Features

- 🎯 Custom-trained YOLOv8 model
- 📷 Real-time webcam detection
- 🌐 IP camera support (mobile streaming)
- 🖼️ Image-based detection
- ⚡ GPU acceleration (CUDA supported)
- 📊 FPS display for performance monitoring
- 🧩 Modular code structure

---

## 🛠️ Technologies Used

- Python  
- YOLOv8 (Ultralytics)  
- OpenCV  
- PyTorch  
- NumPy  

---
<img width="1890" height="1004" alt="Screenshot 2026-04-06 014926" src="https://github.com/user-attachments/assets/ee7dbe12-4da1-4ff9-a1ce-bc3d55f006fe" />
<img width="1919" height="1072" alt="Screenshot 2026-02-21 004456" src="https://github.com/user-attachments/assets/b9564261-e719-4ea2-b45e-538734b02d9d" />


## 📁 Project Structure


RPW_detection_with_yolo/
|
├── best.pt # Trained YOLOv8 model
├── webcam.py # Webcam detection
├── ip_camera.py # IP camera detection
├── image_detect.py # Image detection
├── requirements.txt # Dependencies
└── README.md # Project documentation


---

## ⚙️ Installation

### 1️⃣ Clone the Repository

git clone https://github.com/your-username/RPW_detection_with_yolo.git

cd RPW_detection_with_yolo


---

### 2️⃣ Install Dependencies

pip install -r requirements.txt


---

## ▶️ Usage

### 📷 Webcam Detection

python webcam.py


---

### 🌐 IP Camera Detection

python ip_camera.py

👉 Enter your IP camera URL (Example):

http://192.168.1.5:8080/video


---

### 🖼️ Image Detection

python image_detect.py

👉 Enter full image path when prompted

---

## 📱 IP Camera Setup (Android)

1. Install **IP Webcam** app  
2. Start server  
3. Copy the URL shown  
4. Paste into the program  

---

## 📊 Output

- Displays bounding boxes around detected RPW  
- Shows confidence score  
- Real-time performance with FPS (webcam)  

---

## ⚠️ Notes

- Ensure `best.pt` is in the project root folder  
- For GPU acceleration, install CUDA-compatible PyTorch  
- Press **Q** to exit live detection  

---

## 🔮 Future Enhancements

- 🤖 Robot integration for automated movement  
- 📱 Mobile notifications on detection  
- 🔊 Buzzer alert system  
- 🌐 Web-based live monitoring dashboard  
- 📦 Cloud deployment  

---

## 👨‍💻 Author

**Ilyas**

---

## 📜 License

This project is for educational and research purposes.

---

## ⭐ Support

If you like this project:
- ⭐ Star the repo  
- 🍴 Fork it  
- 🧠 Contribute improvements  

---
