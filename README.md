# 🎭 Smart Emotion & Smile Detector AI

This project is a real-time computer vision application built with Python. It tracks facial expressions using your webcam and acts as an interactive AI observer. 

When the system detects a continuous smile for 5 seconds, it triggers a deeper analysis. It captures a snapshot, calculates the average estimated age to reduce bias, determines the dominant gender and ethnicity, and automatically saves a detailed text report.

## ✨ Features
* **Real-Time Emotion Tracking:** Continuously monitors 7 core emotions (Happy, Sad, Angry, Fear, Disgust, Surprise, Neutral).
* **Time-Triggered Actions:** Requires a sustained 5-second smile to trigger the deep analysis, avoiding accidental snapshots.
* **Accuracy through Mathematics:** Calculates age based on an average of multiple frames to provide a more stable and realistic estimation.
* **Auto-Centered UI:** The camera feed window automatically centers itself on the user's screen regardless of resolution.
* **Automated Reporting:** Generates and saves a `.txt` report alongside a `.jpg` snapshot of the captured moment.

## 🛠️ Technologies Used
* **Python 3**
* **OpenCV (`cv2`):** For video capturing, image processing, and UI drawing.
* **DeepFace:** For facial recognition and emotion/demographic analysis.
* **Tkinter:** To dynamically calculate screen resolution for UI centering.

## 🚀 How to Run

1. Clone this repository to your local machine.
2. Ensure you have the required libraries installed:
   ```bash
   pip install opencv-python deepface numpy
   # 🎭 Smart Emotion & Smile Detector AI

This project is a real-time computer vision application built with Python. It tracks facial expressions using your webcam and acts as an interactive AI observer. 

When the system detects a continuous smile for 5 seconds, it triggers a deeper analysis. It captures a snapshot, calculates the average estimated age to reduce bias, determines the dominant gender and ethnicity, and automatically saves a detailed text report.

## ✨ Features
* **Real-Time Emotion Tracking:** Continuously monitors 7 core emotions (Happy, Sad, Angry, Fear, Disgust, Surprise, Neutral).
* **Time-Triggered Actions:** Requires a sustained 5-second smile to trigger the deep analysis, avoiding accidental snapshots.
* **Accuracy through Mathematics:** Calculates age based on an average of multiple frames to provide a more stable and realistic estimation.
* **Auto-Centered UI:** The camera feed window automatically centers itself on the user's screen regardless of resolution.
* **Automated Reporting:** Generates and saves a `.txt` report alongside a `.jpg` snapshot of the captured moment.

## 🛠️ Technologies Used
* **Python 3**
* **OpenCV (`cv2`):** For video capturing, image processing, and UI drawing.
* **DeepFace:** For facial recognition and emotion/demographic analysis.
* **Tkinter:** To dynamically calculate screen resolution for UI centering.

## 🚀 How to Run

1. Clone this repository to your local machine.
2. Ensure you have the required libraries installed:
   ```bash
   pip install opencv-python deepface numpy
