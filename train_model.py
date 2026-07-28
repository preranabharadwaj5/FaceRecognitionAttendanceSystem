import os
import cv2
import json
import numpy as np

DATASET_PATH = "dataset"
MODEL_DIR = "models"

os.makedirs(MODEL_DIR, exist_ok=True)

recognizer = cv2.face.LBPHFaceRecognizer_create()

faces = []
labels = []

label_map = {}
current_label = 0

print("=" * 50)
print("TRAINING MODEL")
print("=" * 50)

for folder in sorted(os.listdir(DATASET_PATH)):

    folder_path = os.path.join(DATASET_PATH, folder)

    if not os.path.isdir(folder_path):
        continue

    try:
        name, roll_no = folder.rsplit("_", 1)
    except ValueError:
        print(f"Skipping invalid folder name: {folder}")
        continue

    label_map[current_label] = {
        "roll_no": roll_no
    }

    for image_name in os.listdir(folder_path):

        image_path = os.path.join(folder_path, image_name)

        image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)

        if image is None:
            continue

        faces.append(image)
        labels.append(current_label)

    current_label += 1

labels = np.array(labels)

if len(faces) == 0:
    print("No training images found.")
    exit()

recognizer.train(faces, labels)

recognizer.save(os.path.join(MODEL_DIR, "trainer.yml"))

with open(os.path.join(MODEL_DIR, "labels.json"), "w") as file:
    json.dump(label_map, file, indent=4)

print("\nTraining Complete!")

print(f"Students : {len(label_map)}")
print(f"Images   : {len(faces)}")