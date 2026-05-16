import sqlite3
import os

DB_NAME = "taskss.db"
UPLOAD_DIR = "uploads"

os.makedirs(UPLOAD_DIR, exist_ok=True)

conn = sqlite3.connect(DB_NAME, check_same_thread=False)
c = conn.cursor()

c.execute("""
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    meeting_name TEXT,
    task_name TEXT,
    manager_name TEXT,
    due_date TEXT,
    status TEXT,
    submitted_at TEXT,
    file_path TEXT,
    review_status TEXT,
    review_notes TEXT
)
""")

conn.commit()
