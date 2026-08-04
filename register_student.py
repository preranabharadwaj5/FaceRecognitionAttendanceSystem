import os
import cv2

from utils.detector import detect_faces
from utils.dataset import save_face

print("=" * 50)
print("FACE RECOGNITION ATTENDANCE SYSTEM")
print("=" * 50)

name = input("Enter Student Name : ").strip()
roll_no = input("Enter Roll Number : ").strip()
department = input("Enter Department : ").strip()
semester = input("Enter Semester : ").strip()

folder_name = f"{name}_{roll_no}"
dataset_path = os.path.join("dataset", folder_name)

os.makedirs(dataset_path, exist_ok=True)

camera = cv2.VideoCapture(0)

count = 0

print("\nCapturing face images...")
print("Look at the camera.")

while count < 50:

    success, frame = camera.read()

    if not success:
        break

    faces = detect_faces(frame)

    print("Type:", type(faces))
    print("Value:", faces)
    
    break

    for (x, y, w, h) in faces:

        face = frame[y:y+h, x:x+w]

        count += 1

        save_face(face, dataset_path, count)

        cv2.rectangle(
            frame,
            (x, y),
            (x+w, y+h),
            (0,255,0),
            2
        )

        cv2.putText(
            frame,
            f"Images: {count}/50",
            (20,40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0,255,0),
            2
        )

    cv2.imshow("Register Student", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

camera.release()
cv2.destroyAllWindows()

print(f"\nSuccessfully captured {count} images!")