import sqlite3
import random

def setup_database():
    conn = sqlite3.connect('data.db')
    cursor = conn.cursor()
    cursor.execute('CREATE TABLE IF NOT EXISTS numbers (id INTEGER PRIMARY KEY AUTOINCREMENT, value INTEGER)')
    cursor.execute('DELETE FROM numbers')
    data = [(random.randint(1, 50),) for _ in range(15)]
    cursor.executemany('INSERT INTO numbers (value) VALUES (?)', data)
    conn.commit()
    conn.close()
    print("Database initialized with random numbers.")

if __name__ == "__main__":
    setup_database()
