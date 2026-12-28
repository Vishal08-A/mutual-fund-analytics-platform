import sqlite3

conn = sqlite3.connect("bluestock_mf.db")
cursor = conn.cursor()

with open("sql/queries.sql", "r") as file:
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