"""RAG package — lazy exports to avoid circular imports on index build."""
from rag.embeddings import EmbeddingModel
from rag.vector_store import VectorStore

__all__ = ["EmbeddingModel", "VectorStore", "DrugInteractionRetriever"]


def __getattr__(name: str):
    if name == "DrugInteractionRetriever":
        from rag.retriever import DrugInteractionRetriever

        return DrugInteractionRetriever
    raise AttributeError(name)
