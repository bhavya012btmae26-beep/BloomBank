import sqlite3

DB_PATH = "bloombank.db"


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def create_tables():
    with get_connection() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS goals (
                id            INTEGER PRIMARY KEY AUTOINCREMENT,
                name          TEXT    NOT NULL,
                target_paise  INTEGER NOT NULL CHECK (target_paise > 0),
                deadline      TEXT    NOT NULL,
                created_at    TEXT    NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS transactions (
                id            INTEGER PRIMARY KEY AUTOINCREMENT,
                goal_id       INTEGER NOT NULL
                              REFERENCES goals(id) ON DELETE CASCADE,
                amount_paise  INTEGER NOT NULL CHECK (amount_paise != 0),
                txn_date      TEXT    NOT NULL,
                note          TEXT
            )
            """
        )