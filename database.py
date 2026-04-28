import sqlite3

DB_NAME = "clinic.db"

def connect():
    return sqlite3.connect(DB_NAME)

def create_tables():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS patients (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        document TEXT UNIQUE NOT NULL,
        age INTEGER,
        phone TEXT,
        eps TEXT
    )
    """)

    conn.commit()
    conn.close()