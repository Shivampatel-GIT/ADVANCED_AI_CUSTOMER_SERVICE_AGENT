
import streamlit as st

from services.ticket_service import get_customer_tickets


def show_ticket_ui(customer_id):

    st.title("🎫 My Support Tickets")

    tickets = get_customer_tickets(customer_id)

    if not tickets:
        st.info("You have not created any support tickets yet.")
        return

    st.write(f"Total tickets: {len(tickets)}")

    for ticket in tickets:

        ticket_id = ticket["ticket_id"]

        with st.expander(
            f"Ticket #{ticket_id} — {ticket['status']}"
        ):

            st.write(
                "**Category:**",
                ticket["category"]
            )

            st.write(
                "**Description:**",
                ticket["description"]
            )

            st.write(
                "**Priority:**",
                ticket["priority"]
            )

            st.write(
                "**Assigned To:**",
                ticket["assigned_to"]
            )

            st.write(
                "**Order ID:**",
                ticket["order_id"] or "Not provided"
            )

            st.write(
                "**Created At:**",
                ticket["created_at"]
            )
