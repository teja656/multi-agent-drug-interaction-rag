"""Analysis service wrapping MultiAgentOrchestrator with error handling."""
from __future__ import annotations

import sys
from pathlib import Path
from typing import Optional, Tuple

ROOT = Path(__file__).resolve().parent.parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from agents.orchestrator import MultiAgentOrchestrator
from utils.schemas import AnalysisResponse

_orchestrator: Optional[MultiAgentOrchestrator] = None


def get_orchestrator() -> MultiAgentOrchestrator:
    global _orchestrator
    if _orchestrator is None:
        _orchestrator = MultiAgentOrchestrator()
    return _orchestrator


def run_analysis(drug_input: str) -> Tuple[Optional[AnalysisResponse], Optional[str]]:
    text = (drug_input or "").strip()
    if not text:
        return None, "Please enter at least two drug names separated by commas."
    try:
        response = get_orchestrator().analyze_drugs(text)
        return response, None
    except ValueError as exc:
        return None, str(exc)
    except FileNotFoundError as exc:
        return None, (
            f"Knowledge base or vector index not found: {exc}. "
            "Run python run.py --setup-only first."
        )
    except Exception as exc:
        return None, f"Analysis failed: {type(exc).__name__}: {exc}"
