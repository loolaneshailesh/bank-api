import sqlite3

def init_db():
    conn = sqlite3.connect("bank.db")
    cursor = conn.cursor()
    cursor.execute("""CREATE TABLE IF NOT EXISTS accounts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        account_holder_name TEXT NOT NULL,
        account_type TEXT NOT NULL,
        opening_balance REAL NOT NULL,
        active_status INTEGER NOT NULL,
        linked_services TEXT NOT NULL
    )""")
    conn.commit()
    conn.close()