import sqlite3
import os

DB_PATH = os.path.join("database", "attendance.db")


def get_connection():
    return sqlite3.connect(DB_PATH)


def get_student_by_roll(roll_no):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT name, roll_no, department, semester
        FROM students
        WHERE roll_no=?
    """, (roll_no,))

    student = cursor.fetchone()

    conn.close()

    if student:
        return {
            "name": student[0],
            "roll_no": student[1],
            "department": student[2],
            "semester": student[3]
        }

    return None