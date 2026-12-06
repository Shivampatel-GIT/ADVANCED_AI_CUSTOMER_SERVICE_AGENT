
from knowledge_base.rag_engine import rag_engine
from knowledge_base.answer_engine import answer_policy_question


# Step 1: Load documents
count = rag_engine.load_documents()

print("Documents loaded:", count)


# Step 2: Build FAISS index
total = rag_engine.build_index()

print("FAISS vectors indexed:", total)


# Step 3: Customer questions
questions = [
    "My laptop arrived broken. Can I get my money back?",
    "How long do I have to return a product?",
    "How long does delivery normally take?",
    "Does my electronic product have a warranty?",
    "Do you provide international shipping?"
]


# Step 4: Generate answers
for question in questions:

    print("\n" + "=" * 60)

    print("CUSTOMER:", question)

    result = answer_policy_question(question)

    print("\nAI AGENT:", result["response"])

    print("\nSOURCES:", result["sources"])
