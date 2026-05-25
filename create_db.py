import sqlite3

conn = sqlite3.connect('cafe_orders.db')
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    item_name TEXT,
    quantity INTEGER,
    price REAL,
    total REAL,
    status TEXT
)
''')

conn.commit()
conn.close()
print("Database and table created successfully!")
