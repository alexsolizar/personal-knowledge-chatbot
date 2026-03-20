from config.config import CHUNK_SIZE, CHUNK_OVERLAP
from utils.document_handler import DocumentHandler
from utils.text_chunker import TextChunker
from utils.embedding_generator import EmbeddingGenerator
from utils.vector_store import VectorStore


class KnowledgePipeline:
    def __init__(self):
        self.doc_handler = DocumentHandler()
        self.chunker = TextChunker(chunk_size=CHUNK_SIZE, chunk_overlap=CHUNK_OVERLAP)
        self.embedder = EmbeddingGenerator()

        # Initialize after first embedding (to get dimension)
        self.vector_store = None

    # =========================
    # Ingestion Pipeline
    # =========================
    def ingest(self, file_path: str):
        print("📄 Processing document...")
        doc = self.doc_handler.process_file(file_path)

        print("✂️ Chunking...")
        chunks = self.chunker.chunk_document(doc)

        print("🧠 Generating embeddings...")
        chunks_with_embeddings = self.embedder.embed_chunks(chunks)

        if self.vector_store is None:
            dim = len(chunks_with_embeddings[0]["embedding"])
            self.vector_store = VectorStore(dim=dim)

        print("📦 Storing in vector DB...")
        self.vector_store.add(chunks_with_embeddings)

        print("💾 Saving index...")
        self.vector_store.save()

        print(f"✅ Ingestion complete: {len(chunks)} chunks added.")

    # =========================
    # Query Pipeline
    # =========================
    def query(self, question: str, top_k: int = 5):
        if self.vector_store is None:
            raise ValueError("Vector store not initialized. Ingest documents first.")

        print("🔍 Embedding query...")
        query_embedding = self.embedder.embed_query(question)

        print("📚 Retrieving relevant chunks...")
        results = self.vector_store.search(query_embedding, top_k=top_k)

        return results
    

# Example Usage
# from pipeline import KnowledgePipeline

# if __name__ == "__main__":
#     pipeline = KnowledgePipeline()

#     # Ingest document
#     pipeline.ingest("sample.pdf")

#     # Query
#     results = pipeline.query("What is this document about?")

#     print("\n--- Top Results ---\n")
#     for r in results:
#         print(f"[Source: {r['metadata']['source']}]")
#         print(r["text"][:300])
#         print("-" * 50)