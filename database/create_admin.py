
import os
import bcrypt

from dotenv import load_dotenv

from database.connection import (
    get_connection,
    initialize_database
)

load_dotenv()

# Initialize database and create missing tables
initialize_database()

username = os.getenv("ADMIN_USERNAME")
password = os.getenv("ADMIN_PASSWORD")

if not username or not password or len(password) < 12:
    raise ValueError(
        "Set ADMIN_USERNAME and a 12+ character "
        "ADMIN_PASSWORD in .env"
    )

password_hash = bcrypt.hashpw(
    password.encode("utf-8"),
    bcrypt.gensalt()
).decode("utf-8")

conn = get_connection()

try:

    existing = conn.execute("""
        SELECT user_id
        FROM users
        WHERE username = ?
    """, (username,)).fetchone()

    if existing:
        print("Admin account already exists.")

    else:

        conn.execute("""
            INSERT INTO users
            (customer_id, username, password_hash, role)
            VALUES (NULL, ?, ?, 'admin')
        """, (username, password_hash))

        conn.commit()

        print("Admin account created successfully.")

finally:
    conn.close()
