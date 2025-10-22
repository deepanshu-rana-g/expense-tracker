import sqlite3

def connect():
    return sqlite3.connect('expenses.db')

def create_table():
    conn = connect()
    conn.execute('''CREATE TABLE IF NOT EXISTS expenses
                    (id INTEGER PRIMARY KEY AUTOINCREMENT,
                     name TEXT,
                     amount REAL,
                     category TEXT)''')
    conn.close()

def add_expense(name, amount, category):
    conn = connect()
    conn.execute("INSERT INTO expenses (name, amount, category) VALUES (?, ?, ?)",
                 (name, amount, category))
    conn.commit()
    conn.close()

def get_expenses():
    conn = connect()
    cursor = conn.execute("SELECT * FROM expenses")
    data = cursor.fetchall()
    conn.close()
    return data
