
from services.email_service import send_email


def notify_ticket_created(
    customer_email,
    ticket_id,
    priority
):

    subject = f"Support Ticket #{ticket_id} Created"

    body = f"""
Your support ticket has been registered.

Ticket ID: {ticket_id}
Priority: {priority}

Our support team will review your request.
"""

    return send_email(
        customer_email,
        subject,
        body
    )
