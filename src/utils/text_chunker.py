from typing import List, Dict, Any
from langchain.text_splitter import RecursiveCharacterTextSplitter


class TextChunker:
    def __init__(
        self,
        chunk_size: int = 800,
        chunk_overlap: int = 100,
    ):
        """
        Args:
            chunk_size: Target size of each chunk (characters, approx tokens)
            chunk_overlap: Overlap between chunks for context preservation
        """
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap

        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=self.chunk_size,
            chunk_overlap=self.chunk_overlap,
            separators=[
                "\n\n",  # paragraph
                "\n",    # line
                ". ",    # sentence
                " ",     # word
                ""       # fallback
            ]
        )

    # =========================
    # Public API
    # =========================
    def chunk_document(self, document: Dict[str, Any]) -> List[Dict[str, Any]]:
        """
        Takes Phase 1 output and returns chunked documents with metadata.
        """
        text = document["text"]

        chunks = self.splitter.split_text(text)

        chunked_docs = []
        for i, chunk in enumerate(chunks):
            chunked_docs.append({
                "chunk_id": i,
                "text": chunk,
                "metadata": {
                    "source": document.get("file_name"),
                    "file_type": document.get("file_type"),
                    "chunk_index": i,
                    "total_chunks": len(chunks),
                }
            })

        return chunked_docs

    def chunk_text(self, text: str) -> List[str]:
        """
        Utility method if you only need raw chunked strings.
        """
        return self.splitter.split_text(text)