#!/usr/bin/env python3
"""Build FAISS index from knowledge base."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from utils.config import settings
from rag.vector_store import VectorStore


def build_index():
    kb = settings.knowledge_file
    if not kb.exists():
        from datasets.download_datasets import build_knowledge_base

        build_knowledge_base()
    store = VectorStore()
    n = store.build_from_jsonl(kb)
    print(f"Indexed {n} documents -> {settings.vector_store_dir}")


if __name__ == "__main__":
    build_index()
