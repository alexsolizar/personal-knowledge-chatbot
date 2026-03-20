import faiss
import numpy as np
from typing import List, Dict, Any
import pickle
import os


class VectorStore:
    def __init__(self, dim: int, index_path: str = "faiss.index", metadata_path: str = "metadata.pkl"):
        self.dim = dim
        self.index_path = index_path
        self.metadata_path = metadata_path

        self.index = faiss.IndexFlatL2(dim)
        self.metadata = []

    # =========================
    # Add Data
    # =========================
    def add(self, chunked_docs: List[Dict[str, Any]]):
        embeddings = np.array([doc["embedding"] for doc in chunked_docs]).astype("float32")

        self.index.add(embeddings)
        self.metadata.extend(chunked_docs)

    # =========================
    # Search
    # =========================
    def search(self, query_embedding: np.ndarray, top_k: int = 5):
        query_embedding = np.array([query_embedding]).astype("float32")

        distances, indices = self.index.search(query_embedding, top_k)

        results = []
        for idx in indices[0]:
            if idx < len(self.metadata):
                results.append(self.metadata[idx])

        return results

    # =========================
    # Persistence
    # =========================
    def save(self):
        faiss.write_index(self.index, self.index_path)
        with open(self.metadata_path, "wb") as f:
            pickle.dump(self.metadata, f)

    def load(self):
        if os.path.exists(self.index_path):
            self.index = faiss.read_index(self.index_path)

        if os.path.exists(self.metadata_path):
            with open(self.metadata_path, "rb") as f:
                self.metadata = pickle.load(f)