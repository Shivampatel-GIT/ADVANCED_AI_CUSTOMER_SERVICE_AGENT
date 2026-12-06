
import uuid
import streamlit as st

from services.conversation_service import save_message
from agent.orchestrator import process_message


def show_chat_ui(customer_id):

    st.title("🤖 AI Customer Support")
    st.caption("Ask questions about orders, refunds, returns and complaints.")

    # 1. Create unique session ID
    if "session_id" not in st.session_state:
        st.session_state.session_id = str(uuid.uuid4())

    # 2. Store conversation in Streamlit session
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    # 3. Optional Order ID
    order_id = st.text_input(
        "Order ID (optional)",
        placeholder="Example: ORD1001"
    )

    # 4. Display previous messages
    for chat in st.session_state.chat_history:
        with st.chat_message(chat["role"]):
            st.write(chat["content"])

    # 5. Get customer message
    message = st.chat_input("How can I help you?")

    if message:

        # Display and store user message
        st.session_state.chat_history.append({
            "role": "user",
            "content": message
        })

        with st.chat_message("user"):
            st.write(message)

        # 6. Save user message in database
        save_message(
            customer_id,
            st.session_state.session_id,
            "user",
            message
        )

        # 7. Call backend agent
        try:
            result = process_message(
                message=message,
                customer_id=customer_id,
                order_id=order_id.strip() or None
            )

            response = result.get(
                "response",
                "Sorry, I could not process your request."
            )

            # Display assistant response
            with st.chat_message("assistant"):
                st.write(response)

                if result.get("ticket_id"):
                    st.info(f"Ticket ID: {result['ticket_id']}")

                if result.get("priority"):
                    st.caption(f"Priority: {result['priority']}")

            # Store assistant response in session
            st.session_state.chat_history.append({
                "role": "assistant",
                "content": response
            })

            # 8. Save assistant response in database
            save_message(
                customer_id,
                st.session_state.session_id,
                "assistant",
                response
            )

        except Exception as error:
            st.error(f"Something went wrong: {error}")
