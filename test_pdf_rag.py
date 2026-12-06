from knowledge_base.pdf_index import pdf_knowledge_base

pdf_knowledge_base.build()

results = pdf_knowledge_base.search(
    "What is the refund time?"
)

for item in results:
    print(item["source"], item["page"])
    print(item["content"])
    print("Score:", item["score"])
