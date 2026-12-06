
import streamlit as st

def show_refund_ui():

    st.title("Refund Management")

    st.write("Check and submit customer refunds.")

    order_id = st.text_input("Enter Order ID")

    if st.button("Check Refund Eligibility"):

        if order_id:
            st.success(f"Checking refund eligibility for {order_id}")
        else:
            st.warning("Please enter an Order ID")
