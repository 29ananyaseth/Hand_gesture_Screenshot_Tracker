# 📸 Hand Gesture Screenshot Taker

A real-time computer vision tool that captures screenshots using a simple **V-sign (✌️) hand gesture**. With MediaPipe for hand tracking and OpenCV for video processing, this project makes screenshot-taking **hands-free, fast, and intuitive**.

---

## 🚀 Features

* Detects **V-sign gesture** in real time
* Automatically captures and saves screenshots
* Works without keyboard or mouse
* Uses **MediaPipe**, **OpenCV**, and **PyAutoGUI**
* Lightweight and easy to run

---

## 🖥️ Tech Stack

* **Python**
* **OpenCV**
* **MediaPipe**
* **PyAutoGUI**

---

## 📦 Installation

Install required libraries:

```bash
pip install opencv-python mediapipe pyautogui
```

---

## ▶️ How to Run

```bash
python hand_screenshot.py
```

* Show a **V-sign (✌️)** gesture in front of the camera
* Screenshot will be saved as:

  ```
  screenshot_<timestamp>.png
  ```
* Press **Q** to exit

---

## 📁 Project Structure

```
│── hand_screenshot.py
│── README.md

