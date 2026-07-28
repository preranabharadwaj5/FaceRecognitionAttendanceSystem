from flask import Flask, render_template, Response
import sqlite3
import csv
import io
from datetime import datetime


# -------------------------------------------------
# Flask Application
# -------------------------------------------------

app = Flask(__name__)


# -------------------------------------------------
# Database Path
# -------------------------------------------------

DB_PATH = "database/attendance.db"


# -------------------------------------------------
# Database Connection
# -------------------------------------------------

def get_db_connection():

    conn = sqlite3.connect(DB_PATH)

    # Allows accessing columns using names
    # Example: record["name"]
    conn.row_factory = sqlite3.Row

    return conn


# -------------------------------------------------
# Home / Dashboard
# -------------------------------------------------

@app.route("/")
def home():

    conn = get_db_connection()

    # Get all registered students
    students = conn.execute(
        """
        SELECT *
        FROM students
        ORDER BY id DESC
        """
    ).fetchall()

    # Get today's date
    today = datetime.now().strftime("%Y-%m-%d")

    # Get today's attendance
    attendance = conn.execute(
        """
        SELECT *
        FROM attendance
        WHERE date = ?
        ORDER BY time DESC
        """,
        (today,)
    ).fetchall()

    conn.close()

    # Dashboard statistics
    total_students = len(students)
    present_today = len(attendance)

    return render_template(
        "index.html",
        students=students,
        attendance=attendance,
        total_students=total_students,
        present_today=present_today,
        today=today
    )


# -------------------------------------------------
# Attendance History
# -------------------------------------------------

@app.route("/history")
def attendance_history():

    conn = get_db_connection()

    # Get all attendance records
    records = conn.execute(
        """
        SELECT roll_no, name, date, time
        FROM attendance
        ORDER BY date DESC, time DESC
        """
    ).fetchall()

    conn.close()

    return render_template(
        "history.html",
        records=records
    )


# -------------------------------------------------
# Export Attendance to CSV
# -------------------------------------------------

@app.route("/export")
def export_attendance():

    conn = get_db_connection()

    # Get all attendance records
    records = conn.execute(
        """
        SELECT roll_no, name, date, time
        FROM attendance
        ORDER BY date DESC, time DESC
        """
    ).fetchall()

    conn.close()

    # Create CSV file in memory
    output = io.StringIO()

    writer = csv.writer(output)

    # CSV column headings
    writer.writerow([
        "Roll Number",
        "Name",
        "Date",
        "Time"
    ])

    # Write attendance records
    for record in records:

        writer.writerow([
            record["roll_no"],
            record["name"],
            record["date"],
            record["time"]
        ])

    csv_data = output.getvalue()

    output.close()

    # Return CSV file for download
    return Response(
        csv_data,
        mimetype="text/csv",
        headers={
            "Content-Disposition":
            "attachment; filename=attendance.csv"
        }
    )


# -------------------------------------------------
# Run Flask Application
# -------------------------------------------------

if __name__ == "__main__":

    app.run(debug=True)