
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DB_PATH = BASE_DIR / "data" / "customer_support.db"

SCHEMA_PATH = BASE_DIR / "database" / "schema.sql"


def get_connection():

    DB_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    conn = sqlite3.connect(DB_PATH)

    conn.row_factory = sqlite3.Row

    conn.execute("PRAGMA foreign_keys = ON")

    return conn


def initialize_database():

    conn = get_connection()

    try:
        with open(SCHEMA_PATH, "r", encoding="utf-8") as file:

            schema = file.read()

        conn.executescript(schema)

        conn.commit()

        print("Database initialized successfully.")

    finally:
        conn.close()
