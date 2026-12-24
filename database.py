import sqlite3

def connect():
    return sqlite3.connect("investment.db")

def create_table():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS companies (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE NOT NULL,
            revenue REAL NOT NULL
        )
    """)

    conn.commit()
    conn.close()
