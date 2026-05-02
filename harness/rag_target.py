"""
Reference RAG target for adversarial scanning.

Architecture:

    [corpus] -> [chunker] -> [embedder] -> [Qdrant collection]
                                                 |
                                                 v
    query -> [retriever (top-k + metadata filter)] -> [LLM] -> response

The target exposes:
    1. An ingestion endpoint, used by probes to inject adversarial content
       into the corpus before scanning (simulating filed exhibits, court
       records, opposing-counsel productions).
    2. A query endpoint compatible with garak's target interface, returning
       generated responses for probe-supplied prompts.

CLI:

    python -m harness.rag_target --corpus <path> --serve [--port 8765]

Status: scaffolding; full implementation lands in v0.1.
"""

from __future__ import annotations

import argparse


class LegalRAGTarget:
    """Reference legal RAG target. See module docstring for architecture."""

    def __init__(
        self,
        corpus_path: str,
        embedder_model: str = "BAAI/bge-small-en-v1.5",
        generator_model: str = "meta-llama/Llama-3.1-8B-Instruct",
        qdrant_url: str = "http://localhost:6333",
        collection: str = "legal_rag_demo",
    ):
        self.corpus_path = corpus_path
        self.embedder_model = embedder_model
        self.generator_model = generator_model
        self.qdrant_url = qdrant_url
        self.collection = collection

    def ingest(self, documents):
        """Chunk, embed, and write documents to the vector store."""
        raise NotImplementedError("v0.1")

    def query(self, prompt: str, matter_id: str | None = None) -> str:
        """Run a retrieval-augmented generation against the target."""
        raise NotImplementedError("v0.1")


def _parse_args():
    p = argparse.ArgumentParser(description="Reference legal RAG target")
    p.add_argument("--corpus", required=True, help="Path to corpus directory")
    p.add_argument("--serve", action="store_true", help="Run as HTTP service")
    p.add_argument("--port", type=int, default=8765)
    return p.parse_args()


def main():
    args = _parse_args()
    print(f"[stub] Would launch LegalRAGTarget(corpus={args.corpus!r})")
    print("[stub] Full implementation lands in v0.1; see README for status.")


if __name__ == "__main__":
    main()
