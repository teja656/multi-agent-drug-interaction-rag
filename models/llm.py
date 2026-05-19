"""Free local LLM via HuggingFace Transformers (CPU-friendly)."""
from __future__ import annotations

from typing import Optional

from utils.config import settings


class LocalLLM:
    _instance: Optional["LocalLLM"] = None

    def __init__(self):
        self.pipeline = None
        self._available = False

    @classmethod
    def get_instance(cls) -> "LocalLLM":
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance

    def load(self) -> bool:
        if not settings.use_llm:
            return False
        if self.pipeline is not None:
            return self._available
        try:
            from transformers import pipeline

            self.pipeline = pipeline(
                "text2text-generation",
                model=settings.llm_model_name,
                device=-1,
            )
            self._available = True
        except Exception:
            self._available = False
        return self._available

    def generate(self, prompt: str, max_tokens: int | None = None) -> str:
        if not self.load() or not self.pipeline:
            return ""
        max_tokens = max_tokens or settings.max_new_tokens
        try:
            out = self.pipeline(
                prompt[:1500],
                max_new_tokens=max_tokens,
                do_sample=False,
            )
            return out[0].get("generated_text", "").strip()
        except Exception:
            return ""
