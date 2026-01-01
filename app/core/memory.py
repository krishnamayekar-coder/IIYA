import sqlite3

conn = sqlite3.connect("app/data/memory.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS memory (
    id INTEGER PRIMARY KEY,
    role TEXT,
    content TEXT
)
""")
conn.commit()

def save(role, content):
    cursor.execute(
        "INSERT INTO memory (role, content) VALUES (?, ?)",
        (role, content)
    )
    conn.commit()
