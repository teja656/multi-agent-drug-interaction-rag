"""RAG retriever — always returns ranked chunks for UI and agents."""
from __future__ import annotations

from typing import Any, Dict, List

from rag.vector_store import VectorStore
from utils.config import settings
from utils.helpers import normalize_drug_name


def format_source(raw: str | None) -> str:
    if not raw:
        return settings.source_labels["unknown"]
    return settings.source_labels.get(raw, raw.replace("_", " ").title())


class DrugInteractionRetriever:
    def __init__(self, store: VectorStore | None = None):
        self.store = store or VectorStore()
        self._ensure_index()

    def _ensure_index(self):
        if self.store.load():
            return
        from datasets.download_datasets import build_knowledge_base
        from rag.build_index import build_index

        build_knowledge_base()
        build_index()
        if not self.store.load():
            raise RuntimeError("FAISS index could not be loaded. Run: python rag/build_index.py")

    def retrieve_for_pair(self, drug_a: str, drug_b: str) -> List[Dict[str, Any]]:
        a, b = normalize_drug_name(drug_a), normalize_drug_name(drug_b)
        queries = [
            f"drug drug interaction between {a} and {b} severity mechanism",
            f"{a} {b} contraindication adverse effect bleeding toxicity",
            f"interaction {a} plus {b}",
        ]
        seen_ids: set[str] = set()
        merged: List[Dict[str, Any]] = []

        for query in queries:
            try:
                hits = self.store.search(query, top_k=settings.top_k)
            except Exception:
                continue
            for meta, score in hits:
                chunk_id = str(meta.get("id", meta.get("text", "")[:40]))
                if chunk_id in seen_ids:
                    continue
                seen_ids.add(chunk_id)
                merged.append(self._build_chunk(meta, float(score)))

        merged.sort(key=lambda x: x["score"], reverse=True)
        for rank, chunk in enumerate(merged[: settings.top_k], start=1):
            chunk["rank"] = rank

        if not merged:
            merged = self._fallback_chunks(a, b)
        return merged[: settings.top_k]

    def _build_chunk(self, meta: Dict[str, Any], score: float) -> Dict[str, Any]:
        drugs = []
        for key in ("drug_a", "drug_b"):
            v = meta.get(key)
            if v:
                drugs.append(str(v))
        extra = meta.get("drugs") or []
        if isinstance(extra, list):
            drugs.extend([str(d) for d in extra if d])

        text = (meta.get("text") or "").strip()
        return {
            "chunk_id": meta.get("id", "unknown"),
            "text": text,
            "source": format_source(meta.get("source")),
            "source_raw": meta.get("source", "unknown"),
            "score": round(score, 4),
            "rank": 0,
            "drugs": drugs,
            "severity_hint": meta.get("severity"),
            "mechanism_hint": meta.get("mechanism"),
            "metadata": meta,
            "relevant": score >= settings.similarity_threshold,
        }

    def _fallback_chunks(self, a: str, b: str) -> List[Dict[str, Any]]:
        """Keyword scan of metadata when vector search returns nothing."""
        if not self.store.metadata:
            return []
        results = []
        for meta in self.store.metadata:
            text_l = (meta.get("text") or "").lower()
            da = normalize_drug_name(str(meta.get("drug_a", "")))
            db = normalize_drug_name(str(meta.get("drug_b", "")))
            if (da == a and db == b) or (da == b and db == a) or (a in text_l and b in text_l):
                results.append(self._build_chunk(meta, 0.85))
        results.sort(key=lambda x: x["score"], reverse=True)
        for rank, c in enumerate(results, start=1):
            c["rank"] = rank
        return results

    def retrieve_general(self, drugs: List[str]) -> List[Dict[str, Any]]:
        query = " polypharmacy ".join(drugs)
        hits = self.store.search(f"drug interactions {query}", top_k=settings.top_k)
        return [self._build_chunk(m, float(s)) for m, s in hits]
