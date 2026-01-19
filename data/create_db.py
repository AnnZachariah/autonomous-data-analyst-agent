# data/create_db.py
import sqlite3

conn = sqlite3.connect("data/sales.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE sales (
    month TEXT,
    revenue INTEGER
)
""")

data = [
    ("Jan", 120000),
    ("Feb", 115000),
    ("Mar", 72000),
    ("Apr", 118000)
]

cursor.executemany("INSERT INTO sales VALUES (?, ?)", data)
conn.commit()
conn.close()
