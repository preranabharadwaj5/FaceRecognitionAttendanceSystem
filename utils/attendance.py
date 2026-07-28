import sqlite3
import os
from datetime import datetime

DB_PATH = os.path.join("database", "attendance.db")


def mark_attendance(roll_no, name):

    today = datetime.now().strftime("%Y-%m-%d")
    current_time = datetime.now().strftime("%H:%M:%S")

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM attendance
        WHERE roll_no=?
        AND date=?
    """, (roll_no, today))

    already_marked = cursor.fetchone()

    if already_marked:

        conn.close()

        return False

    cursor.execute("""
        INSERT INTO attendance
        (roll_no, name, date, time)
        VALUES (?, ?, ?, ?)
    """, (roll_no, name, today, current_time))

    conn.commit()
    conn.close()

    return True