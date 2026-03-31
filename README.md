# 💤 YouTube Sleep Tracker

A real-time computer vision system that detects when a user falls asleep while watching YouTube and automatically pauses the video.

---

## 📌 Overview

This project uses **MediaPipe Face Mesh** and **OpenCV** to monitor eye activity through a webcam.
When the system detects that the user’s eyes have been closed for a sustained period (indicating sleep), it automatically pauses the YouTube video by simulating a keyboard press.

---

## 🚀 Features

* 👁️ Real-time eye tracking using facial landmarks
* 😴 Sleep detection using Eye Aspect Ratio (EAR)
* ⏸️ Automatic YouTube pause functionality
* 🔁 Cooldown mechanism to prevent repeated triggers
* 🖥️ Works with any browser (Chrome, Edge, Brave, etc.)

---

## 🛠️ Tech Stack

* Python 3.10
* OpenCV
* MediaPipe
* SciPy
* PyAutoGUI
* PyGetWindow

---

## 📂 Project Structure

```
SleepTrackerClean/
│── sleep_tracker.py
│── requirements.txt
│── README.md
```

---

## ⚙️ Setup Instructions

Follow these steps carefully to set up the project from scratch.

---

### 1️⃣ Install Python

Ensure you have **Python 3.10** installed.

Check version:

```
python --version
```

---

### 2️⃣ Create Virtual Environment (Recommended)

Using Conda:

```
conda create -n sleep_env python=3.10 -y
conda activate sleep_env
```

OR using venv:

```
python -m venv venv
venv\Scripts\activate
```

---

### 3️⃣ Install Dependencies

```
pip install -r requirements.txt
```

---

### 4️⃣ Verify Installation

Run:

```
python -c "import mediapipe as mp; print(hasattr(mp, 'solutions'))"
```

Expected output:

```
True
```

---

## ▶️ How to Run

1. Open a YouTube video in your browser
2. Make sure the browser window is visible (not minimized)
3. Run the script:

```
python sleep_tracker.py
```

4. A webcam window will open
5. When your eyes remain closed for ~5 seconds:

   * The system detects sleep
   * Automatically pauses the video

Press **`q`** to exit.

---

## 🧠 How It Works

### Eye Aspect Ratio (EAR)

The system calculates EAR using facial landmarks:

* High EAR → Eyes open
* Low EAR → Eyes closed

If EAR stays below a threshold for a fixed duration → sleep is detected.

---

## ⚠️ Important Notes

* The browser window must be visible for pause control to work
* Lighting conditions affect detection accuracy
* Works best when your face is clearly visible to the webcam

---

## 🧪 Configuration

You can tweak parameters in `sleep_tracker.py`:

```python
EAR_THRESHOLD = 0.22
SLEEP_TIME = 5
COOLDOWN = 10
```

* Lower threshold → stricter detection
* Increase sleep time → fewer false positives

---

## 🚧 Limitations

* Cannot distinguish deep sleep vs long blink perfectly
* Requires webcam access
* Depends on active window focus for keyboard control

---

## 🔮 Future Improvements

* Blink vs sleep classification
* Head nod detection
* Background service (no UI window)
* YouTube tab detection (no focus switching)
* Mobile/Android implementation

---

## 👨‍💻 Author

Kapil Kumar Arya

---

## 📜 License

This project is for educational purposes.
