from flask import Flask, render_template, Response
import sqlite3
import csv
import io
from datetime import datetime

app = Flask(__name__)

DB_PATH = "database/attendance.db"


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


@app.route("/")
def dashboard():
    conn = get_connection()
    cursor = conn.cursor()

    today = datetime.now().strftime("%Y-%m-%d")

    cursor.execute("SELECT COUNT(*) FROM students")
    total_students = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM attendance WHERE date=?",
        (today,)
    )
    present_today = cursor.fetchone()[0]

    cursor.execute(
        """
        SELECT roll_no, name, date, time
        FROM attendance
        WHERE date=?
        ORDER BY time DESC
        """,
        (today,)
    )
    attendance = cursor.fetchall()

    cursor.execute(
        """
        SELECT roll_no, name, department, semester
        FROM students
        ORDER BY roll_no
        """
    )
    students = cursor.fetchall()

    conn.close()

    return render_template(
        "index.html",
        today=today,
        total_students=total_students,
        present_today=present_today,
        attendance=attendance,
        students=students
    )


@app.route("/history")
def history():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT roll_no, name, date, time
        FROM attendance
        ORDER BY date DESC, time DESC
    """)

    records = cursor.fetchall()

    conn.close()

    return render_template(
        "history.html",
        records=records
    )


@app.route("/export")
def export():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT roll_no, name, date, time
        FROM attendance
        ORDER BY date DESC, time DESC
    """)

    rows = cursor.fetchall()

    conn.close()

    output = io.StringIO()

    writer = csv.writer(output)

    writer.writerow([
        "Roll Number",
        "Name",
        "Date",
        "Time"
    ])

    for row in rows:
        writer.writerow([
            row["roll_no"],
            row["name"],
            row["date"],
            row["time"]
        ])

    output.seek(0)

    return Response(
        output,
        mimetype="text/csv",
        headers={
            "Content-Disposition":
            "attachment; filename=attendance.csv"
        }
    )


if __name__ == "__main__":
    app.run(debug=True)