
import sqlite3
from config import DATABASE_PATH


def initialize_database():

    connection = sqlite3.connect(DATABASE_PATH)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS task_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            goal TEXT,
            command TEXT,
            exit_code INTEGER,
            output TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


def save_step(goal, command, exit_code, output):

    connection = sqlite3.connect(DATABASE_PATH)

    connection.execute("""
        INSERT INTO task_history
        (goal, command, exit_code, output)
        VALUES (?, ?, ?, ?)
    """, (goal, command, exit_code, output))

    connection.commit()
    connection.close()


def get_history(goal, limit=5):

    connection = sqlite3.connect(DATABASE_PATH)

    rows = connection.execute("""
        SELECT command, exit_code, output
        FROM task_history
        WHERE goal = ?
        ORDER BY id DESC
        LIMIT ?
    """, (goal, limit)).fetchall()

    connection.close()

    history = []

    for command, exit_code, output in reversed(rows):
        history.append(
            f"Command: {command}\n"
            f"Exit code: {exit_code}\n"
            f"Output: {output[:1500]}"
        )

    return "\n\n".join(history)

