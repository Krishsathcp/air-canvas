# 🟡 Air Canvas – Draw in the Air using OpenCV

This project lets you draw in the air using a **yellow-colored object** (like a remote or marker cap) detected by your webcam.  
It uses **OpenCV** and **NumPy** to track color movements in real time, converting them into digital strokes on a virtual canvas.

---

## 🎯 Features

- Real-time drawing using a colored object
- Clickable **CLEAR** and **EXIT** buttons
- Adjustable frame rate for smooth performance
- Works with any yellow object (color can be changed via HSV range)
- Lightweight and easy to run (no extra dependencies)

---

## 🧠 How It Works

1. The webcam feed is captured and converted to the **HSV color space**.
2. A **color mask** isolates pixels within the chosen yellow range.
3. The program tracks the object’s movement (contour center).
4. Continuous motion draws lines on an invisible canvas.
5. The canvas is merged back into the video feed for display.

---

## ⚙️ Requirements

Install all dependencies:

```bash
pip install -r requirements.txt

```

---

## ▶️ Run the Project

```bash
python air_canvas.py

```
