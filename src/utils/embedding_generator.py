from typing import List, Dict, Any
from sentence_transformers import SentenceTransformer
import numpy as np


class EmbeddingGenerator:
    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        """
        Offline embedding model using sentence-transformers.
        """
        self.model = SentenceTransformer(model_name)

    def embed_chunks(self, chunks: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Convert chunk text into embeddings and attach vectors.
        """
        texts = [chunk["text"] for chunk in chunks]

        embeddings = self.model.encode(
            texts,
            show_progress_bar=True,
            convert_to_numpy=True
        )

        for chunk, embedding in zip(chunks, embeddings):
            chunk["embedding"] = embedding

        return chunks

    def embed_query(self, query: str) -> np.ndarray:
        """
        Embed a user query.
        """
        return self.model.encode(query, convert_to_numpy=True)