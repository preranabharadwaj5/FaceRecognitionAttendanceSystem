import os
import cv2
import json

from utils.detector import detect_faces
from utils.database_utils import get_student_by_roll
from utils.attendance import mark_attendance

# -----------------------------
# Load trained model
# -----------------------------
MODEL_PATH = os.path.join("models", "trainer.yml")
LABELS_PATH = os.path.join("models", "labels.json")

recognizer = cv2.face.LBPHFaceRecognizer_create()

recognizer.read(MODEL_PATH)

with open(LABELS_PATH, "r") as file:
    labels = json.load(file)

# -----------------------------
# Start Camera
# -----------------------------
camera = cv2.VideoCapture(0)

print("=" * 50)
print("FACE RECOGNITION ATTENDANCE SYSTEM")
print("=" * 50)
print("\nStarting Face Recognition...")

while True:

    success, frame = camera.read()

    if not success:
        print("Could not access webcam.")
        break

    gray, faces = detect_faces(frame)

    for (x, y, w, h) in faces:

        face = gray[y:y+h, x:x+w]
        face = cv2.resize(face, (200, 200))

        label, confidence = recognizer.predict(face)

        # Ignore poor matches
        if confidence > 80:
            cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 0, 255), 2)

            cv2.putText(
                frame,
                "Unknown",
                (x, y - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 0, 255),
                2
            )

            continue

        roll_no = labels[str(label)]["roll_no"]

        student = get_student_by_roll(roll_no)

        if student:

            attendance_marked = mark_attendance(
                student["roll_no"],
                student["name"]
            )

            if attendance_marked:
                status = "Attendance Marked"
                color = (0, 255, 0)
            else:
                status = "Already Marked Today"
                color = (0, 165, 255)

            display_text = (
                f"{student['name']} | "
                f"Roll: {student['roll_no']}"
            )

        else:

            display_text = "Student Not Found"
            status = ""
            color = (0, 0, 255)

        # Draw face rectangle
        cv2.rectangle(
            frame,
            (x, y),
            (x + w, y + h),
            color,
            2
        )

        # Student Name
        cv2.putText(
            frame,
            display_text,
            (x, y - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            color,
            2
        )

        # Attendance Status
        cv2.putText(
            frame,
            status,
            (x, y + h + 25),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            color,
            2
        )

    cv2.imshow("Face Recognition Attendance", frame)

    key = cv2.waitKey(1)

    if key == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()