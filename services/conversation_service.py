
from database.connection import get_connection


def save_message(customer_id, session_id, role, message):

    conn = get_connection()

    try:
        conn.execute("""
            INSERT INTO conversations
            (customer_id, session_id, role, message)
            VALUES (?, ?, ?, ?)
        """, (customer_id, session_id, role, message))

        conn.commit()

    finally:
        conn.close()


def get_conversation(customer_id, session_id):

    conn = get_connection()

    try:
        rows = conn.execute("""
            SELECT role, message, created_at
            FROM conversations
            WHERE customer_id = ?
            AND session_id = ?
            ORDER BY message_id
        """, (customer_id, session_id)).fetchall()

        return [dict(row) for row in rows]

    finally:
        conn.close()


def get_customer_history(customer_id):

    conn = get_connection()

    try:
        rows = conn.execute("""
            SELECT session_id, role, message, created_at
            FROM conversations
            WHERE customer_id = ?
            ORDER BY message_id DESC
        """, (customer_id,)).fetchall()

        return [dict(row) for row in rows]

    finally:
        conn.close()
