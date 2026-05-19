"""FAISS vector store for medical knowledge chunks."""
from __future__ import annotations

import json
import pickle
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import faiss
import numpy as np

from rag.embeddings import EmbeddingModel
from utils.config import settings


class VectorStore:
    def __init__(self, index_dir: Path | None = None):
        self.index_dir = index_dir or settings.vector_store_dir
        self.index_dir.mkdir(parents=True, exist_ok=True)
        self.index_path = self.index_dir / "faiss.index"
        self.meta_path = self.index_dir / "metadata.pkl"
        self.embedder = EmbeddingModel.get_instance()
        self.index: Optional[faiss.IndexFlatIP] = None
        self.metadata: List[Dict[str, Any]] = []

    def build_from_jsonl(self, jsonl_path: Path) -> int:
        records = []
        with open(jsonl_path, encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    records.append(json.loads(line))
        if not records:
            raise ValueError(f"No records in {jsonl_path}")

        texts = [r["text"] for r in records]
        vectors = self.embedder.encode(texts).astype("float32")
        dim = vectors.shape[1]
        self.index = faiss.IndexFlatIP(dim)
        self.index.add(vectors)
        self.metadata = records
        self.save()
        return len(records)

    def save(self):
        if self.index is None:
            return
        faiss.write_index(self.index, str(self.index_path))
        with open(self.meta_path, "wb") as f:
            pickle.dump(self.metadata, f)

    def load(self) -> bool:
        if not self.index_path.exists() or not self.meta_path.exists():
            return False
        self.index = faiss.read_index(str(self.index_path))
        with open(self.meta_path, "rb") as f:
            self.metadata = pickle.load(f)
        return True

    def search(self, query: str, top_k: int | None = None) -> List[Tuple[Dict[str, Any], float]]:
        top_k = top_k or settings.top_k
        if self.index is None and not self.load():
            raise FileNotFoundError("Vector index not built. Run: python rag/build_index.py")

        qv = self.embedder.encode_query(query).astype("float32").reshape(1, -1)
        scores, indices = self.index.search(qv, min(top_k, len(self.metadata)))
        results = []
        for score, idx in zip(scores[0], indices[0]):
            if idx < 0:
                continue
            results.append((self.metadata[idx], float(score)))
        return results
