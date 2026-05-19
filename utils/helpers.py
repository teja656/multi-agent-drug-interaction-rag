"""Shared helper utilities."""
import re
from typing import List


def normalize_drug_name(name: str) -> str:
    """Normalize drug name for matching."""
    if not name:
        return ""
    cleaned = re.sub(r"[^\w\s-]", "", name.strip().lower())
    return re.sub(r"\s+", " ", cleaned)


def parse_drug_list(text: str) -> List[str]:
    """Parse comma/newline separated drug names."""
    if not text or not text.strip():
        return []
    parts = re.split(r"[,;\n]+", text)
    drugs = [normalize_drug_name(p) for p in parts if p.strip()]
    seen = set()
    unique = []
    for d in drugs:
        if d and d not in seen:
            seen.add(d)
            unique.append(d)
    return unique


def drug_pair_key(a: str, b: str) -> tuple:
    """Canonical unordered pair key."""
    na, nb = normalize_drug_name(a), normalize_drug_name(b)
    return (na, nb) if na <= nb else (nb, na)
