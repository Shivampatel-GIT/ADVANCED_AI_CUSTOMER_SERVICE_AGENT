
from datetime import datetime, timedelta
from database.connection import get_connection


def find_old_open_tickets(hours=24):

    cutoff = (
        datetime.now() - timedelta(hours=hours)
    ).strftime("%Y-%m-%d %H:%M:%S")

    conn = get_connection()

    try:
        rows = conn.execute("""
            SELECT ticket_id, customer_id, priority
            FROM support_tickets
            WHERE status = 'OPEN'
            AND created_at <= ?
        """, (cutoff,)).fetchall()

        return [dict(row) for row in rows]

    finally:
        conn.close()
