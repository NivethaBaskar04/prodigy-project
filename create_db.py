import sqlite3

# Connect to SQLite database
con = sqlite3.connect('database.db')
cur = con.cursor()

# Execute SQL command to create table
cur.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    role TEXT NOT NULL
)
""")

con.commit()
con.close()

print("Database created successfully.")