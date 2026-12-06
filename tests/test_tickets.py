
from database.seed import seed_database

from services.escalation_service import handle_escalation
from services.ticket_service import (
    get_customer_tickets,
    update_ticket_status,
    assign_ticket
)


def run_test():

    seed_database()

    # Create high-priority complaint
    result = handle_escalation(
        customer_id="C101",
        order_id="ORD1001",
        category="COMPLAINT",
        message=(
            "My laptop is damaged. "
            "I need immediate assistance."
        )
    )

    print("\nTICKET CREATION:", result)

    ticket_id = result["ticket_id"]

    # Assign ticket
    assignment = assign_ticket(
        ticket_id,
        "Support_Agent_01"
    )

    print("\nASSIGNMENT:", assignment)

    # Update status
    status = update_ticket_status(
        ticket_id,
        "IN_PROGRESS"
    )

    print("\nSTATUS:", status)

    # Retrieve customer tickets
    tickets = get_customer_tickets("C101")

    print("\nCUSTOMER TICKETS:")

    for ticket in tickets:
        print(ticket)


if __name__ == "__main__":
    run_test()
