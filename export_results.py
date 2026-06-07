import sqlite3
import csv

# Connect to database
conn = sqlite3.connect("exam.db")
cursor = conn.cursor()

# Fetch all records
cursor.execute("""
SELECT id, name, email, score, total, percentage, status, exam_date
FROM results
""")

rows = cursor.fetchall()

# Create CSV file
with open("results.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    # Header
    writer.writerow([
        "ID",
        "Name",
        "Email",
        "Score",
        "Total Questions",
        "Percentage",
        "Status",
        "Exam Date"
    ])

    # Data
    writer.writerows(rows)

conn.close()

print("Results exported successfully to results.csv")