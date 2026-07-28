import sqlite3
import os

# Database file path
DB_PATH = os.path.join("database", "attendance.db")


def create_database():
    """
    Creates the students table if it doesn't exist.
    """

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            roll_no TEXT UNIQUE NOT NULL,
            department TEXT NOT NULL,
            semester TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def add_student(name, roll_no, department, semester):
    """
    Adds a student to the database.
    """

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    try:
        cursor.execute("""
            INSERT INTO students (name, roll_no, department, semester)
            VALUES (?, ?, ?, ?)
        """, (name, roll_no, department, semester))

        conn.commit()
        print("✅ Student added successfully!")

    except sqlite3.IntegrityError:
        print("⚠️ Student with this Roll Number already exists!")

    finally:
        conn.close()


def get_all_students():
    """
    Returns all student records.
    """

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    conn.close()

    return students


if __name__ == "__main__":

    create_database()

    print("✅ Database created successfully!")

    # Test entry (remove later)
    add_student(
        "Prerana",
        "09",
        "AIML",
        "6"
    )

    print("\nStudent Records:")
    print(get_all_students())