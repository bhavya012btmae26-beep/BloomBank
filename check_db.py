import db

db.create_tables()

with db.get_connection() as conn:
    rows = conn.execute(
        "SELECT name FROM sqlite_master WHERE type='table'"
    ).fetchall()

for row in rows:
    print(row["name"])