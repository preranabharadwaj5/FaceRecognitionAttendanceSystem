import sqlite3

conn = sqlite3.connect("database/attendance.db")
cursor = conn.cursor()

print("STUDENTS:")
cursor.execute("SELECT * FROM students")
students = cursor.fetchall()

for student in students:
    print(student)

print("\nATTENDANCE RECORDS:")
cursor.execute("SELECT * FROM attendance")
attendance = cursor.fetchall()

for record in attendance:
    print(record)

conn.close()