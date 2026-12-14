
import sqlite3
from pathlib import Path

# Store the database in the main ContextAI project folder
BASE_DIR = Path(__file__).resolve().parent.parent
DATABASE_PATH = BASE_DIR / "contextai.db"


def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def initialize_database():
    with get_connection() as connection:

        connection.execute("""
            CREATE TABLE IF NOT EXISTS conversations (
                conversation_id TEXT PRIMARY KEY,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        connection.execute("""
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                conversation_id TEXT NOT NULL,
                role TEXT NOT NULL,
                content TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (conversation_id)
                    REFERENCES conversations(conversation_id)
                    ON DELETE CASCADE
            )
        """)


def save_message(conversation_id, role, content):
    with get_connection() as connection:

        connection.execute(
            """
            INSERT OR IGNORE INTO conversations (conversation_id)
            VALUES (?)
            """,
            (conversation_id,)
        )

        connection.execute(
            """
            INSERT INTO messages (conversation_id, role, content)
            VALUES (?, ?, ?)
            """,
            (conversation_id, role, content)
        )



def get_messages(conversation_id):
    with get_connection() as connection:

        cursor = connection.execute(
            """
            SELECT role, content, created_at
            FROM messages
            WHERE conversation_id = ?
            ORDER BY id
            """,
            (conversation_id,)
        )

        return [
            {
                "role": row[0],
                "content": row[1],
                "created_at": row[2]
            }
            for row in cursor.fetchall()
        ]

def delete_conversation(conversation_id):
    with get_connection() as connection:
        connection.execute(
            "DELETE FROM conversations WHERE conversation_id = ?",
            (conversation_id,)
        )

def get_all_conversations():
    with get_connection() as connection:
        cursor = connection.execute(
            """
            SELECT
                c.conversation_id,
                c.created_at,
                (
                    SELECT content
                    FROM messages
                    WHERE conversation_id = c.conversation_id
                      AND role = 'user'
                    ORDER BY id
                    LIMIT 1
                ) AS title
            FROM conversations c
            ORDER BY c.created_at DESC
            """
        )

        return [
            {
                "conversation_id": row[0],
                "created_at": row[1],
                "title": row[2] or "New Conversation"
            }
            for row in cursor.fetchall()
        ]


def get_conversation_messages(conversation_id):
    return get_messages(conversation_id)
