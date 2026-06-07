import sqlite3
import random
from datetime import datetime, timedelta

conn = sqlite3.connect("exam.db")
cursor = conn.cursor()

students = [
    ("Rahul Sharma", "rahul@gmail.com"),
    ("Priya Verma", "priya@gmail.com"),
    ("Amit Kumar", "amit@gmail.com"),
    ("Sneha Patil", "sneha@gmail.com"),
    ("Karan Singh", "karan@gmail.com"),
    ("Neha Joshi", "neha@gmail.com"),
    ("Rohit Gupta", "rohit@gmail.com"),
    ("Anjali Deshmukh", "anjali@gmail.com"),
    ("Vikram Shah", "vikram@gmail.com"),
    ("Pooja Mehta", "pooja@gmail.com")
]

for i in range(50):

    name, email = random.choice(students)

    score = random.randint(8, 20)

    total = 20

    percentage = round((score / total) * 100, 2)

    if percentage >= 50:
        status = "PASS"
    else:
        status = "FAIL"

    exam_date = (
        datetime.now() - timedelta(days=random.randint(0, 30))
    ).strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute(
        """
        INSERT INTO results
        (name, email, score, total, percentage, status, exam_date)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        (
            name,
            email,
            score,
            total,
            percentage,
            status,
            exam_date
        )
    )

conn.commit()
conn.close()

print("50 sample records inserted successfully!")