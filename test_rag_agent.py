
from agent.orchestrator import process_message


customer_id = "C101"

questions = [
    "What is your refund policy?",
    "How many days do I have to return a product?",
    "How long does shipping take?",
    "What is your warranty period?",
    "Do you provide international shipping?"
]


for question in questions:

    print("\nCUSTOMER:", question)

    result = process_message(
        message=question,
        customer_id=customer_id
    )

    print("INTENT:", result["intent"])

    print("AGENT:", result["response"])

    print("SOURCES:", result.get("sources", []))
