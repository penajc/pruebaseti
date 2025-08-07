import sqlite3


DB_PATH = 'messages.db'

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS messages (
            message_id TEXT PRIMARY KEY,
            session_id TEXT NOT NULL,
            content TEXT NOT NULL,
            timestamp TEXT NOT NULL,
            sender TEXT NOT NULL,
            word_count INTEGER,
            character_count INTEGER,
            processed_at TEXT
        )
    ''')
    conn.commit()
    conn.close()

def get_connection():
    
    return sqlite3.connect(DB_PATH, check_same_thread=False)