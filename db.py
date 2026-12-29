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
def add_goal(name, target_paise, deadline):
    with get_connection() as conn:
        conn.execute(
            "INSERT INTO goals (name, target_paise, deadline) VALUES (?, ?, ?)",
            (name, target_paise, deadline),
        )


def add_transaction(goal_id, amount_paise, txn_date, note=""):
    with get_connection() as conn:
        conn.execute(
            "INSERT INTO transactions (goal_id, amount_paise, txn_date, note) "
            "VALUES (?, ?, ?, ?)",
            (goal_id, amount_paise, txn_date, note),
        )


def get_goals():
    with get_connection() as conn:
        return conn.execute(
            """
            SELECT goals.*,
                   COALESCE(SUM(transactions.amount_paise), 0) AS saved_paise
            FROM goals
            LEFT JOIN transactions ON transactions.goal_id = goals.id
            GROUP BY goals.id
            ORDER BY goals.id
            """
        ).fetchall()

def get_deposit_dates(goal_id):
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT txn_date FROM transactions "
            "WHERE goal_id = ? AND amount_paise > 0",
            (goal_id,),
        ).fetchall()
    return [row["txn_date"] for row in rows]

def load_demo_data(today):
    """If the database has no goals, add made-up demo goals."""
    if get_goals():
        return
    demo = [
        ("New laptop", 5000000, "2027-06-30", [(500000, -2), (700000, -1), (600000, 0)]),
        ("Goa trip", 2000000, "2027-03-31", [(300000, -1), (200000, 0)]),
        ("Phone", 1500000, "2027-09-30", [(100000, -4)]),
    ]
    for name, target, deadline, deposits in demo:
        add_goal(name, target, deadline)
        goal_id = get_goals()[-1]["id"]
        for paise, months_ago in deposits:
            month = today.year * 12 + today.month - 1 + months_ago
            year, m = divmod(month, 12)
            add_transaction(goal_id, paise, f"{year}-{m + 1:02d}-05", "Demo")