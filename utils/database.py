import sqlite3
from datetime import datetime

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

# Create table if it doesn't exist
cursor.execute("""
CREATE TABLE IF NOT EXISTS jobs (
id INTEGER PRIMARY KEY AUTOINCREMENT,
company TEXT,
title TEXT,
link TEXT,
status TEXT,
run_id TEXT
)
""")

conn.commit()


def create_run():
    return datetime.now().strftime("%Y%m%d_%H%M%S")


def job_processed_this_run(link, run_id):

    cursor.execute(
        "SELECT id FROM jobs WHERE link=? AND run_id=?",
        (link, run_id)
    )

    return cursor.fetchone() is not None


def insert_job(company, title, link, status, run_id):

    try:

        cursor.execute(
            """
            INSERT INTO jobs (company,title,link,status,run_id)
            VALUES (?,?,?,?,?)
            """,
            (company, title, link, status, run_id)
        )

        conn.commit()

    except sqlite3.IntegrityError:
        # ignore duplicates safely
        pass


def get_all_jobs():

    cursor.execute(
        "SELECT company,title,link,status FROM jobs"
    )

    return cursor.fetchall()