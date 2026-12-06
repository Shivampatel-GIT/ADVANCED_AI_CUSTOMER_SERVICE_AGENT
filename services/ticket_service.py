
from database.connection import get_connection


def create_ticket(
    customer_id,
    description,
    category="GENERAL",
    order_id=None,
    priority="MEDIUM"
):

    conn = get_connection()

    try:
        cursor = conn.cursor()

        # Verify customer exists
        cursor.execute("""
            SELECT customer_id
            FROM customers
            WHERE customer_id = ?
        """, (customer_id,))

        if not cursor.fetchone():
            return {
                "success": False,
                "message": "Customer not found."
            }

        # Verify order belongs to customer
        if order_id:

            cursor.execute("""
                SELECT order_id
                FROM orders
                WHERE order_id = ?
                AND customer_id = ?
            """, (order_id, customer_id))

            if not cursor.fetchone():
                return {
                    "success": False,
                    "message": "Invalid customer order."
                }

        cursor.execute("""
            INSERT INTO support_tickets
            (
                customer_id,
                order_id,
                category,
                description,
                priority,
                status,
                assigned_to
            )
            VALUES (?, ?, ?, ?, ?, 'OPEN', 'UNASSIGNED')
        """, (
            customer_id,
            order_id,
            category,
            description,
            priority
        ))

        ticket_id = cursor.lastrowid

        conn.commit()

        return {
            "success": True,
            "ticket_id": ticket_id,
            "message": "Support ticket created successfully."
        }

    except Exception:
        conn.rollback()
        raise

    finally:
        conn.close()


def get_customer_tickets(customer_id):

    conn = get_connection()

    try:
        cursor = conn.cursor()

        cursor.execute("""
            SELECT *
            FROM support_tickets
            WHERE customer_id = ?
            ORDER BY created_at DESC
        """, (customer_id,))

        return [dict(row) for row in cursor.fetchall()]

    finally:
        conn.close()


def update_ticket_status(ticket_id, status):

    allowed_statuses = [
        "OPEN",
        "IN_PROGRESS",
        "RESOLVED",
        "CLOSED"
    ]

    if status not in allowed_statuses:
        return {
            "success": False,
            "message": "Invalid ticket status."
        }

    conn = get_connection()

    try:
        cursor = conn.cursor()

        cursor.execute("""
            UPDATE support_tickets
            SET status = ?
            WHERE ticket_id = ?
        """, (status, ticket_id))

        if cursor.rowcount == 0:
            return {
                "success": False,
                "message": "Ticket not found."
            }

        conn.commit()

        return {
            "success": True,
            "message": "Ticket status updated."
        }

    except Exception:
        conn.rollback()
        raise

    finally:
        conn.close()


def assign_ticket(ticket_id, agent_name):

    if not agent_name.strip():
        return {
            "success": False,
            "message": "Agent name is required."
        }

    conn = get_connection()

    try:
        cursor = conn.cursor()

        cursor.execute("""
            UPDATE support_tickets
            SET assigned_to = ?
            WHERE ticket_id = ?
        """, (agent_name, ticket_id))

        if cursor.rowcount == 0:
            return {
                "success": False,
                "message": "Ticket not found."
            }

        conn.commit()

        return {
            "success": True,
            "message": "Ticket assigned successfully."
        }

    except Exception:
        conn.rollback()
        raise

    finally:
        conn.close()
