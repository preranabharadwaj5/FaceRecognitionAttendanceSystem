# 🎓 Face Recognition Attendance System

A **Python-based Face Recognition Attendance System** that automatically recognizes registered students using **OpenCV's LBPH Face Recognizer**, records attendance in an **SQLite** database, and provides a **Flask Web Dashboard** to view attendance history and export attendance records as CSV.

---

## 📌 Features

- 👤 Student Registration
- 📸 Face Dataset Collection
- 🧠 Face Recognition using LBPH Algorithm
- ✅ Automatic Attendance Marking
- 🚫 Prevents Duplicate Attendance
- 🗄️ SQLite Database Integration
- 🌐 Flask Web Dashboard
- 📊 Dashboard Statistics
- 📜 Attendance History
- 📄 Export Attendance to CSV

---

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Backend Development |
| OpenCV | Face Detection & Recognition |
| Flask | Web Framework |
| SQLite | Database |
| HTML | Frontend |
| CSS | Styling |
| Git | Version Control |
| GitHub | Project Hosting |

---

# 📂 Project Structure

```text
FaceRecognitionAttendanceSystem/
│
├── attendance/
├── database/
├── dataset/
├── models/
├── screenshots/
├── static/
├── templates/
├── utils/
│
├── app.py
├── register_student.py
├── take_attendance.py
├── train_model.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

# ⚙️ Installation

### Clone the Repository

```bash
git clone https://github.com/preranabharadwaj5/FaceRecognitionAttendanceSystem.git
```

### Go to the Project Folder

```bash
cd FaceRecognitionAttendanceSystem
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

# ▶️ Running the Project

### Register Student

```bash
python register_student.py
```

### Train the Model

```bash
python train_model.py
```

### Take Attendance

```bash
python take_attendance.py
```

### Launch Dashboard

```bash
python app.py
```

Open your browser and visit:

```
http://127.0.0.1:5000
```

---

# 📸 Screenshots

## 🏠 Dashboard

![Dashboard](screenshots/dashboard.png)

---

## 📋 Attendance History

![Attendance History](screenshots/history.png)

---

## 📷 Student Registration

![Student Registration](screenshots/register.png)

---

## 🧠 Face Recognition

![Face Recognition](screenshots/recognition.png)

---

## 📄 CSV Export

![CSV Export](screenshots/csv_export.png)

---

# ⚙️ System Workflow

```text
                    Webcam
                       │
                       ▼
            Face Detection (OpenCV)
                       │
                       ▼
          Face Recognition (LBPH Model)
                       │
                       ▼
          Student Identification
                       │
                       ▼
        Attendance Stored in SQLite
                       │
                       ▼
            Flask Web Dashboard
                       │
       ┌───────────────┴───────────────┐
       ▼                               ▼
Attendance History              Export CSV
```

---

# 🎯 Learning Outcomes

This project helped me gain practical experience in:

- Computer Vision using OpenCV
- Face Detection and Recognition
- Flask Web Development
- SQLite Database Management
- Python Programming
- HTML & CSS
- Git & GitHub
- Building an end-to-end AI application

---

# 🚀 Future Improvements

- 🔐 Admin Login System
- 📅 Filter Attendance by Date
- 🔍 Search Student Records
- 📊 Attendance Analytics Dashboard
- 📧 Email Attendance Reports
- ☁️ Cloud Deployment
- 👥 Multi-face Recognition
- 📱 Mobile Responsive Interface

---

# 👩‍💻 Author

**Prerana Bharadwaj**

- 🎓 BE – Artificial Intelligence & Machine Learning
- 🔗 GitHub: https://github.com/preranabharadwaj5

---

# ⭐ Support

If you found this project useful, consider giving it a **⭐ Star** on GitHub!