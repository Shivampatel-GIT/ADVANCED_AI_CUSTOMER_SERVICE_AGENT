
import streamlit as st

from services.order_service import get_order


def show_order_ui(customer_id):

    st.title("📦 Order Tracking")

    st.write("Check the current status of your order.")

    order_id = st.text_input(
        "Enter your Order ID",
        placeholder="ORD1001"
    )

    if st.button("Track Order"):

        if not order_id.strip():
            st.warning("Please enter an Order ID.")

        else:
            order = get_order(
                order_id.strip(),
                customer_id
            )

            if order:

                st.success("Order found!")

                col1, col2 = st.columns(2)

                with col1:
                    st.metric(
                        "Product",
                        order["product"]
                    )

                    st.metric(
                        "Amount",
                        f"₹{order['amount']:,.2f}"
                    )

                with col2:
                    st.metric(
                        "Order ID",
                        order["order_id"]
                    )

                    st.metric(
                        "Order Status",
                        order["status"]
                    )

            else:
                st.error(
                    "Order not found for this customer."
                )
