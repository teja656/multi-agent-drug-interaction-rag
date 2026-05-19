"""SentenceTransformer embeddings wrapper."""
from __future__ import annotations

from typing import List, Optional

import numpy as np

from utils.config import settings


class EmbeddingModel:
    _instance: Optional["EmbeddingModel"] = None

    def __init__(self, model_name: str | None = None):
        self.model_name = model_name or settings.embedding_model
        self._model = None

    @classmethod
    def get_instance(cls) -> "EmbeddingModel":
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance

    def _load(self):
        if self._model is None:
            from sentence_transformers import SentenceTransformer

            self._model = SentenceTransformer(self.model_name)

    def encode(self, texts: List[str]) -> np.ndarray:
        self._load()
        return np.array(self._model.encode(texts, show_progress_bar=False, normalize_embeddings=True))

    def encode_query(self, text: str) -> np.ndarray:
        return self.encode([text])[0]
