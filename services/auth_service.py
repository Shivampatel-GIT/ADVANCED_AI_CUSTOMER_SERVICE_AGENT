
import bcrypt
from database.connection import get_connection


def register_user(customer_id, username, password):

    if not username.strip() or len(password) < 8:
        return {"success": False, "message": "Enter a username and password of at least 8 characters."}

    password_hash = bcrypt.hashpw(
        password.encode("utf-8"),
        bcrypt.gensalt()
    ).decode("utf-8")

    conn = get_connection()

    try:
        conn.execute("""
            INSERT INTO users
            (customer_id, username, password_hash, role)
            VALUES (?, ?, ?, 'customer')
        """, (customer_id, username, password_hash))

        conn.commit()

        return {"success": True, "message": "Registration successful."}

    except Exception:
        return {"success": False, "message": "Username or customer account already exists."}

    finally:
        conn.close()


def login_user(username, password):

    conn = get_connection()

    try:
        user = conn.execute("""
            SELECT * FROM users WHERE username = ?
        """, (username,)).fetchone()

        if not user:
            return None

        valid = bcrypt.checkpw(
            password.encode("utf-8"),
            user["password_hash"].encode("utf-8")
        )

        if valid:
            return {
                "username": user["username"],
                "customer_id": user["customer_id"],
                "role": user["role"]
            }

        return None

    finally:
        conn.close()
