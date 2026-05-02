"""
Reference RAG target harness.

Provides a Garak-compatible target wrapper around a representative legal
RAG stack (LangChain + Qdrant + an open-weight LLM) so that the probes
in this package can be exercised end-to-end during development and demos.

This is a reference implementation, not a production deployment pattern.
"""

__version__ = "0.1.0-dev"
