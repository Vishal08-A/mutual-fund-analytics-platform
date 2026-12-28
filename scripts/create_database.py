
import sqlite3
from pathlib import Path

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DB_PATH = PROJECT_ROOT / "data" / "db" / "bluestock_mf.db"
SCHEMA_PATH = PROJECT_ROOT / "sql" / "schema.sql"

# Connect to SQLite database
DB_PATH.parent.mkdir(parents=True, exist_ok=True)
conn = sqlite3.connect(DB_PATH)

# Enable foreign key validation
conn.execute("PRAGMA foreign_keys = ON")

# Read SQL schema
with open(SCHEMA_PATH, "r", encoding="utf-8") as file:
    schema = file.read()

# Execute table creation statements
conn.executescript(schema)

print("DATABASE CREATED SUCCESSFULLY")

# Display tables
cursor = conn.cursor()
cursor.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type = 'table'
    ORDER BY name
""")

print("\nTABLES:")
for table in cursor.fetchall():
    print(table[0])

conn.close()
