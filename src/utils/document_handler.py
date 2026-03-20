import os
import re
from typing import Dict, Any

import pdfplumber
from docx import Document


class DocumentHandler:
    SUPPORTED_TYPES = [".pdf", ".docx", ".txt"]

    def __init__(self):
        pass

    # =========================
    # Public API
    # =========================
    def process_file(self, file_path: str) -> Dict[str, Any]:
        """
        Main entry point for Phase 1.
        Returns structured document output.
        """
        self._validate_file(file_path)

        ext = os.path.splitext(file_path)[1].lower()

        if ext == ".pdf":
            raw_text = self._extract_pdf(file_path)
        elif ext == ".docx":
            raw_text = self._extract_docx(file_path)
        elif ext == ".txt":
            raw_text = self._extract_txt(file_path)
        else:
            raise ValueError(f"Unsupported file type: {ext}")

        cleaned_text = self._clean_text(raw_text)

        return {
            "file_name": os.path.basename(file_path),
            "file_type": ext,
            "text": cleaned_text,
            "length": len(cleaned_text),
        }

    # =========================
    # Validation
    # =========================
    def _validate_file(self, file_path: str):
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")

        ext = os.path.splitext(file_path)[1].lower()
        if ext not in self.SUPPORTED_TYPES:
            raise ValueError(f"Unsupported file type: {ext}")

    # =========================
    # Extraction Methods
    # =========================
    def _extract_pdf(self, file_path: str) -> str:
        text = []

        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text.append(page_text)

        return "\n".join(text)

    def _extract_docx(self, file_path: str) -> str:
        doc = Document(file_path)
        paragraphs = [p.text for p in doc.paragraphs if p.text.strip()]
        return "\n".join(paragraphs)

    def _extract_txt(self, file_path: str) -> str:
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            return f.read()

    # =========================
    # Cleaning Pipeline
    # =========================
    def _clean_text(self, text: str) -> str:
        text = self._normalize_whitespace(text)
        text = self._remove_headers_footers(text)
        text = self._fix_encoding_issues(text)
        return text.strip()

    def _normalize_whitespace(self, text: str) -> str:
        # Replace multiple spaces/newlines with single
        text = re.sub(r"\s+", " ", text)
        text = re.sub(r"\n+", "\n", text)
        return text

    def _remove_headers_footers(self, text: str) -> str:
        """
        Basic heuristic:
        Removes repeated lines (common in headers/footers).
        """
        lines = text.split("\n")
        line_counts = {}

        for line in lines:
            line_counts[line] = line_counts.get(line, 0) + 1

        # Remove lines repeated too often (heuristic threshold)
        cleaned_lines = [
            line for line in lines if line_counts[line] < 5
        ]

        return "\n".join(cleaned_lines)

    def _fix_encoding_issues(self, text: str) -> str:
        # Remove weird unicode artifacts
        text = text.encode("utf-8", "ignore").decode("utf-8")
        return text

if __name__ == "__main__":
    handler = DocumentHandler()

    result = handler.process_file("sample.pdf")

    print("File:", result["file_name"])
    print("Length:", result["length"])
    print("Preview:", result["text"][:500])