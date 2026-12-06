
from database.connection import get_connection


def check_refund_eligibility(order_id, customer_id):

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

        if not order:
            return {
                "eligible": False,
                "reason": "Order not found."
            }

        status = order["status"].upper()
        damaged = order["damaged"]

        if status == "DELIVERED" and damaged == 1:
            return {
                "eligible": True,
                "reason": "Product delivered in damaged condition."
            }

        return {
            "eligible": False,
            "reason": "Order does not meet refund eligibility criteria."
        }

    finally:
        conn.close()
