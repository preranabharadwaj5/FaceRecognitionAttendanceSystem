import cv2
import os

IMAGE_SIZE = (200, 200)

def save_face(face, folder_path, count):
    """
    Resize and save detected face image.
    """

    # Convert to grayscale
    gray_face = cv2.cvtColor(face, cv2.COLOR_BGR2GRAY)

    # Resize image
    gray_face = cv2.resize(gray_face, IMAGE_SIZE)

    filename = os.path.join(folder_path, f"img_{count}.jpg")

    cv2.imwrite(filename, gray_face)