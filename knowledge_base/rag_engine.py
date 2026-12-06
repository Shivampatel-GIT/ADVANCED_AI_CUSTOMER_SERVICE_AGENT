from pathlib import Path

import faiss
import numpy as np

from sentence_transformers import SentenceTransformer


BASE_DIR = Path(__file__).resolve().parent
POLICY_DIR = BASE_DIR / "policies"

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


class RAGEngine:

    def __init__(self):

        self.documents = []
        self.model = SentenceTransformer(MODEL_NAME)
        self.index = None

    # --------------------------------
    # 1. Load policy documents
    # --------------------------------

    def load_documents(self):

        self.documents = []

        for file_path in POLICY_DIR.glob("*.txt"):

            text = file_path.read_text(
                encoding="utf-8"
            )

            chunks = self.create_chunks(text)

            for chunk in chunks:

                self.documents.append({
                    "source": file_path.name,
                    "content": chunk
                })

        return len(self.documents)

    # --------------------------------
    # 2. Text chunking
    # --------------------------------

    def create_chunks(
        self,
        text,
        chunk_size=100,
        overlap=20
    ):

        words = text.split()
        chunks = []

        start = 0

        while start < len(words):

            end = start + chunk_size

            chunk = " ".join(words[start:end])

            if chunk.strip():
                chunks.append(chunk)

            if end >= len(words):
                break

            start = end - overlap

        return chunks

    # --------------------------------
    # 3. Generate embeddings
    # --------------------------------

    def build_index(self):

        if not self.documents:
            self.load_documents()

        if not self.documents:
            raise ValueError("No policy documents found.")

        texts = [
            doc["content"]
            for doc in self.documents
        ]

        embeddings = self.model.encode(
            texts,
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        embeddings = np.asarray(
            embeddings,
            dtype="float32"
        )

        dimension = embeddings.shape[1]

        # Inner product on normalized vectors
        # is equivalent to cosine similarity.

        self.index = faiss.IndexFlatIP(dimension)

        self.index.add(embeddings)

        return self.index.ntotal

    # --------------------------------
    # 4. Semantic retrieval
    # --------------------------------

    def retrieve(
        self,
        query,
        top_k=3,
        threshold=0.25
    ):

        if not query.strip():
            return []

        if self.index is None:
            self.build_index()

        query_embedding = self.model.encode(
            [query],
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        query_embedding = np.asarray(
            query_embedding,
            dtype="float32"
        )

        k = min(top_k, self.index.ntotal)

        scores, indices = self.index.search(
            query_embedding,
            k
        )

        results = []

        for score, index in zip(
            scores[0],
            indices[0]
        ):

            if index == -1:
                continue

            score = float(score)

            if score < threshold:
                continue

            results.append({
                "source": self.documents[index]["source"],
                "content": self.documents[index]["content"],
                "score": round(score, 4)
            })

        return results


# Reusable instance
rag_engine = RAGEngine()