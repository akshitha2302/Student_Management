import sqlite3

# Connect to database (creates it if it doesn't exist)
conn = sqlite3.connect("student.db")

cursor = conn.cursor()

# Create students table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    department TEXT NOT NULL,
    year INTEGER,
    email TEXT
)
""")

conn.commit()
conn.close()

print("Database created successfully!")