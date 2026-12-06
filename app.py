
import streamlit as st

from database.connection import initialize_database
from services.auth_service import login_user, register_user

initialize_database()

st.set_page_config(
    page_title="AI Customer Support",
    page_icon="🤖",
    layout="wide"
)

if "user" not in st.session_state:
    st.session_state.user = None

if st.session_state.user is None:

    st.title("AI Customer Support Login")

    tab1, tab2 = st.tabs(["Login", "Register"])

    with tab1:
        username = st.text_input("Username", key="login_user")
        password = st.text_input("Password", type="password", key="login_pass")

        if st.button("Login"):
            user = login_user(username, password)

            if user:
                st.session_state.user = user
                st.rerun()
            else:
                st.error("Invalid username or password.")

    with tab2:
        customer_id = st.text_input("Customer ID")
        new_username = st.text_input("Choose Username")
        new_password = st.text_input("Choose Password", type="password")

        if st.button("Register"):
            result = register_user(
                customer_id, new_username, new_password
            )

            if result["success"]:
                st.success(result["message"])
            else:
                st.error(result["message"])

else:

    user = st.session_state.user

    st.sidebar.write(f"Welcome, {user['username']}")

    if st.sidebar.button("Logout"):
        st.session_state.user = None
        st.rerun()

    if user["role"] == "admin":
        from ui.admin_dashboard import show_admin_dashboard
        show_admin_dashboard()

    else:
        from ui.chat_ui import show_chat_ui
        from ui.order_ui import show_order_ui
        from ui.refund_ui import show_refund_ui
        from ui.ticket_ui import show_ticket_ui

        menu = st.sidebar.radio(
            "Navigation",
            ["AI Chatbot", "Order Tracking",
             "Refund Management", "My Support Tickets"]
        )

        customer_id = user["customer_id"]

        if menu == "AI Chatbot":
            show_chat_ui(customer_id)
        elif menu == "Order Tracking":
            show_order_ui(customer_id)
        elif menu == "Refund Management":
            show_refund_ui(customer_id)
        elif menu == "My Support Tickets":
            show_ticket_ui(customer_id)
