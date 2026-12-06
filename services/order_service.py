
from database.connection import get_connection


def get_order(order_id, customer_id):

    conn = get_connection()

    try:
        cursor = conn.cursor()

        cursor.execute("""
            SELECT *
            FROM orders
            WHERE order_id = ?
            AND customer_id = ?
        """, (order_id, customer_id))

        order = cursor.fetchone()

        return dict(order) if order else None

    finally:
        conn.close()


def track_order(order_id, customer_id):

    order = get_order(order_id, customer_id)

    if not order:
        return {
            "success": False,
            "message": "Order not found."
        }

    return {
        "success": True,
        "order": order,
        "message": f"Your order is {order['status']}."
    }
