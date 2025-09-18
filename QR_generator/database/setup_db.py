import sqlite3
import os

def setup_database():
    db_path = os.path.join(os.path.dirname(__file__), "store.db")
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            price REAL NOT NULL,
            qr_code TEXT UNIQUE NOT NULL
        )
    """)
    sample_data = [
        ("Milk", 1.50, "QR123MILK"),
        ("Apple", 0.60, "QR456APPLE"),
        ("Banana", 0.40, "QR789BANANA")
    ]
    for name, price, qr in sample_data:
        cursor.execute("INSERT OR IGNORE INTO products (name, price, qr_code) VALUES (?, ?, ?)", (name, price, qr))
    conn.commit()
    conn.close()
