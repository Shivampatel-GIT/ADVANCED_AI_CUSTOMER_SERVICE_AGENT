from database.connection import get_connection, DB_PATH

print("Database path:", DB_PATH)

conn = get_connection()

tables = conn.execute(
    "SELECT name FROM sqlite_master WHERE type='table'"
).fetchall()

print("Available tables:")

for row in tables:
    print(row["name"])

conn.close()

print("Check completed.")