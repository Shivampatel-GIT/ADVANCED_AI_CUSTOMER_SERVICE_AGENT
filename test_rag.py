from knowledge_base.rag_engine import rag_engine

# Build index
count = rag_engine.build_index()

print("Total chunks:", count)

# Search query
results = rag_engine.retrieve(
    "What is the refund policy?",
    top_k=3
)

# Display results
for result in results:
    print("\nSource:", result["source"])
    print("Score:", result["score"])
    print("Content:", result["content"])