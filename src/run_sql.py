
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

DATABASE = BASE_DIR / "data" / "processed" / "sales.db"
SQL_FILE = BASE_DIR / "sql" / "analysis.sql"

connection = sqlite3.connect(DATABASE)
cursor = connection.cursor()

with open(SQL_FILE, "r", encoding="utf-8") as file:
    queries = file.read().split(";")

for query in queries:
    if query.strip():
        print("\nSQL Query:")
        print(query.strip())

        cursor.execute(query)

        if cursor.description:
            columns = [column[0] for column in cursor.description]
            print("\n", " | ".join(columns))

            for row in cursor.fetchall():
                print(row)

connection.close()

print("\nSQL analysis completed!")
