import sqlite3

conn = sqlite3.connect("exam.db")

cursor = conn.cursor()

cursor.execute("DROP TABLE IF EXISTS results")

conn.commit()

conn.close()

print("Old results table deleted successfully!")