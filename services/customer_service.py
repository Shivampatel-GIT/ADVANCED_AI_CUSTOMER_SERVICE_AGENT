
from database.connection import get_connection


def get_customer(customer_id):

    conn = get_connection()

    try:
        cursor = conn.cursor()

        cursor.execute("""
            SELECT customer_id, name, email, phone
            FROM customers
            WHERE customer_id = ?
        """, (customer_id,))

        customer = cursor.fetchone()

        return dict(customer) if customer else None

    finally:
        conn.close()
