
from knowledge_base.pdf_loader import load_pdf_documents
from knowledge_base.chunker import split_text
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np


class PDFKnowledgeBase:

    def __init__(self):

        self.model = SentenceTransformer(
            "sentence-transformers/all-MiniLM-L6-v2"
        )

        self.index = None
        self.chunks = []

    def build(self):

        documents = load_pdf_documents()

        self.chunks = []

        for doc in documents:

            for chunk in split_text(doc["content"]):

                self.chunks.append({
                    "content": chunk,
                    "source": doc["source"],
                    "page": doc["page"]
                })

        if not self.chunks:
            raise ValueError("No PDF text found.")

        texts = [item["content"] for item in self.chunks]

        embeddings = self.model.encode(
            texts,
            normalize_embeddings=True
        )

        embeddings = np.asarray(
            embeddings, dtype="float32"
        )

        self.index = faiss.IndexFlatIP(
            embeddings.shape[1]
        )

        self.index.add(embeddings)

    def search(self, question, top_k=3):

        if self.index is None:
            raise RuntimeError("Build the PDF index first.")

        query = self.model.encode(
            [question],
            normalize_embeddings=True
        )

        query = np.asarray(query, dtype="float32")

        scores, indices = self.index.search(
            query, min(top_k, len(self.chunks))
        )

        results = []

        for score, index in zip(scores[0], indices[0]):

            if index >= 0 and score >= 0.35:

                item = self.chunks[index]

                results.append({
                    **item,
                    "score": float(score)
                })

        return results


pdf_knowledge_base = PDFKnowledgeBase()
