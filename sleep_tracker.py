import cv2
import mediapipe as mp
import pyautogui
import pygetwindow as gw
import time
from scipy.spatial import distance as dist

# ---------------- CONFIG ----------------
EAR_THRESHOLD = 0.22
SLEEP_TIME = 5
COOLDOWN = 10

LEFT_EYE = [33, 160, 158, 133, 153, 144]
RIGHT_EYE = [362, 385, 387, 263, 373, 380]
# ----------------------------------------


def calculate_ear(landmarks, eye_indices, w, h):
    points = [
        (int(landmarks.landmark[i].x * w),
         int(landmarks.landmark[i].y * h))
        for i in eye_indices
    ]

    v1 = dist.euclidean(points[1], points[5])
    v2 = dist.euclidean(points[2], points[4])
    h_dist = dist.euclidean(points[0], points[3])

    return (v1 + v2) / (2.0 * h_dist)


# 🔥 Focus browser window (YouTube / Chrome / Edge)
def focus_browser():
    keywords = ["YouTube", "Chrome", "Edge", "Brave"]

    for key in keywords:
        windows = gw.getWindowsWithTitle(key)
        if windows:
            try:
                windows[0].activate()
                time.sleep(0.5)
                return True
            except:
                continue
    return False


def main():
    mp_face_mesh = mp.solutions.face_mesh
    mesh = mp_face_mesh.FaceMesh(
        max_num_faces=1,
        refine_landmarks=True,
        min_detection_confidence=0.5,
        min_tracking_confidence=0.5
    )

    cap = cv2.VideoCapture(0)

    sleep_start_time = None
    last_pause_time = 0

    print("Sleep Tracker Started (press 'q' to quit)")

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = mesh.process(rgb)

        h, w, _ = frame.shape

        if results.multi_face_landmarks:
            for face_landmarks in results.multi_face_landmarks:

                left_ear = calculate_ear(face_landmarks, LEFT_EYE, w, h)
                right_ear = calculate_ear(face_landmarks, RIGHT_EYE, w, h)
                avg_ear = (left_ear + right_ear) / 2.0

                if avg_ear < EAR_THRESHOLD:
                    if sleep_start_time is None:
                        sleep_start_time = time.time()

                    elapsed = time.time() - sleep_start_time

                    cv2.putText(frame, f"SLEEP {int(elapsed)}s",
                                (10, 30),
                                cv2.FONT_HERSHEY_SIMPLEX,
                                0.7,
                                (0, 0, 255),
                                2)

                    if elapsed >= SLEEP_TIME:
                        if time.time() - last_pause_time > COOLDOWN:

                            print("Sleep detected → Pausing YouTube")

                            # 🔥 Focus browser first
                            if focus_browser():
                                pyautogui.press("space")
                            else:
                                print("Browser not found")

                            last_pause_time = time.time()
                            sleep_start_time = None

                else:
                    sleep_start_time = None
                    cv2.putText(frame, "AWAKE",
                                (10, 30),
                                cv2.FONT_HERSHEY_SIMPLEX,
                                0.7,
                                (0, 255, 0),
                                2)

        cv2.imshow("Sleep Tracker", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()