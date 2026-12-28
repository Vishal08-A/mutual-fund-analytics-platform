
import sqlite3
from pathlib import Path

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DB_PATH = PROJECT_ROOT / "data" / "db" / "bluestock_mf.db"
SQL_PATH = PROJECT_ROOT / "sql" / "queries.sql"

# Connect to database
conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# Read SQL queries
with open(SQL_PATH, "r", encoding="utf-8") as file:
    sql_script = file.read()

queries = [q.strip() for q in sql_script.split(";") if q.strip()]

for i, query in enumerate(queries, start=1):
    print(f"\nQUERY {i} RESULTS")
    print("-" * 50)

    cursor.execute(query)
    rows = cursor.fetchall()

    for row in rows[:10]:
        print(row)

    print("Rows returned:", len(rows))

conn.close()
