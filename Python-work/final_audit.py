
import os
import sqlite3
import pandas as pd

connection = sqlite3.connect("san_diego_analysis.db")

print("\nDATABASE AUDIT")
print("=" * 50)

tables = pd.read_sql_query("""
SELECT name FROM sqlite_master
WHERE type='table'
ORDER BY name
""", connection)

for table in tables["name"]:
    count = pd.read_sql_query(
        f'SELECT COUNT(*) AS total FROM "{table}"',
        connection
    ).iloc[0]["total"]
    print(f"{table}: {count:,} rows")

connection.close()

print("\nGRAPH FILE AUDIT")
print("=" * 50)

graph_folder = "Graphs"

for file in os.listdir(graph_folder):
    path = os.path.join(graph_folder, file)
    if os.path.isfile(path):
        print(f"{file}: {os.path.getsize(path):,} bytes")

print("\nAUDIT COMPLETED")
