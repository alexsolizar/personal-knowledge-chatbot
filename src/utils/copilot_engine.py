from typing import List, Dict, Any


class CopilotEngine:
    def __init__(self, pipeline, llm):
        """
        pipeline: KnowledgePipeline (Phase 1–4)
        llm: BaseLLM implementation
        """
        self.pipeline = pipeline
        self.llm = llm

    # =========================
    # Prompt Builder
    # =========================
    def _build_prompt(self, query: str, retrieved_chunks: List[Dict[str, Any]]) -> str:
        context = "\n\n".join([
            f"[Source: {chunk['metadata']['source']}]\n{chunk['text']}"
            for chunk in retrieved_chunks
        ])

        prompt = f"""
You are a knowledge assistant. Use ONLY the provided context to answer the question.

If the answer is not in the context, say:
"I could not find this information in the provided documents."

---------------------
Context:
{context}
---------------------

Question: {query}

Answer:
"""
        return prompt

    # =========================
    # Main Query Method
    # =========================
    def ask(self, query: str, top_k: int = 5) -> Dict[str, Any]:
        # Step 1: Retrieve
        retrieved_chunks = self.pipeline.query(query, top_k=top_k)

        # Step 2: Build Prompt
        prompt = self._build_prompt(query, retrieved_chunks)

        # Step 3: Generate Answer
        answer = self.llm.generate(prompt)

        return {
            "answer": answer,
            "sources": [
                {
                    "source": c["metadata"]["source"],
                    "chunk_index": c["metadata"]["chunk_index"]
                }
                for c in retrieved_chunks
            ]
        }