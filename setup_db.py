import sqlite3

conn = sqlite3.connect("financial_pipeline.db")
cursor = conn.cursor()

cursor.execute('''CREATE TABLE IF NOT EXISTS User (
    id TEXT PRIMARY KEY,
    email TEXT UNIQUE,
    name TEXT,
    createdAt TEXT
)''')

cursor.execute('''CREATE TABLE IF NOT EXISTS Document (
    id TEXT PRIMARY KEY,
    title TEXT,
    content TEXT,
    source TEXT,
    ticker TEXT,
    docType TEXT,
    createdAt TEXT,
    userId TEXT
)''')

cursor.execute('''CREATE TABLE IF NOT EXISTS Insight (
    id TEXT PRIMARY KEY,
    type TEXT,
    title TEXT,
    description TEXT,
    documentId TEXT,
    createdAt TEXT
)''')

conn.commit()
conn.close()
print("Database created successfully!")
