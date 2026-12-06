
from database.seed import seed_database
from agent.orchestrator import process_message


seed_database()

customer_id = "C101"
order_id = "ORD1001"

messages = [
    "Hello",
    "Where is my order?",
    "I want a refund for my damaged laptop.",
    "I am not satisfied with your service.",
    "Tell me something about your company."
]

for message in messages:

    print("\nCUSTOMER:", message)

    result = process_message(
        message,
        customer_id,
        order_id
    )

    print("INTENT:", result["intent"])
    print("AGENT:", result["response"])
