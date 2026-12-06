
import streamlit as st
import pandas as pd
from database.connection import get_connection


def show_admin_dashboard():

    st.title("Admin Dashboard")

    conn = get_connection()

    try:
        tickets = pd.read_sql_query(
            "SELECT * FROM support_tickets ORDER BY created_at DESC",
            conn
        )

        refunds = pd.read_sql_query(
            "SELECT * FROM refund_requests ORDER BY created_at DESC",
            conn
        )

    finally:
        conn.close()

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Tickets", len(tickets))
    col2.metric("Open Tickets",
                len(tickets[tickets["status"] == "OPEN"]))
    col3.metric("Refund Requests", len(refunds))

    st.subheader("Support Tickets")

    if not tickets.empty:

        st.dataframe(tickets, use_container_width=True)

        ticket_id = st.number_input(
            "Ticket ID", min_value=1, step=1
        )

        status = st.selectbox(
            "New Status",
            ["OPEN", "IN_PROGRESS", "RESOLVED", "CLOSED"]
        )

        if st.button("Update Ticket"):
            from services.ticket_service import update_ticket_status

            result = update_ticket_status(ticket_id, status)

            if result["success"]:
                st.success(result["message"])
                st.rerun()
            else:
                st.error(result["message"])

    st.subheader("Refund Requests")

    if not refunds.empty:
        st.dataframe(refunds, use_container_width=True)
