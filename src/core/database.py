import sqlite3
import asyncio
from src.core.config import Config

def init_db():
    conn = sqlite3.connect(Config.DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS images (
            filename TEXT PRIMARY KEY,
            data BLOB,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

def save_image(filename: str, data: bytes) -> bool:
    try:
        conn = sqlite3.connect(Config.DB_PATH)
        cursor = conn.cursor()
        cursor.execute(
            'INSERT OR REPLACE INTO images (filename, data) VALUES (?, ?)',
            (filename, data)
        )
        conn.commit()
        conn.close()
        return True
    except Exception:
        return False

def get_image(filename: str) -> bytes:
    try:
        conn = sqlite3.connect(Config.DB_PATH)
        cursor = conn.cursor()
        cursor.execute('SELECT data FROM images WHERE filename = ?', (filename,))
        row = cursor.fetchone()
        conn.close()
        return row[0] if row else None
    except Exception:
        return None

async def periodic_cleanup():
    while True:
        try:
            conn = sqlite3.connect(Config.DB_PATH)
            cursor = conn.cursor()
            cursor.execute('''
                DELETE FROM images 
                WHERE strftime('%s', 'now') - strftime('%s', created_at) > ?
            ''', (Config.FILE_MAX_AGE_SEC,))
            conn.commit()
            conn.close()
        except Exception:
            pass
        await asyncio.sleep(Config.CLEANUP_INTERVAL_SEC)
