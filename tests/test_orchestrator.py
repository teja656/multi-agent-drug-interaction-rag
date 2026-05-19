"""Unit tests for multi-agent orchestrator."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))


def test_warfarin_aspirin_interaction():
    from datasets.download_datasets import build_knowledge_base
    from rag.build_index import build_index
    from agents.orchestrator import MultiAgentOrchestrator

    build_knowledge_base()
    build_index()
    orch = MultiAgentOrchestrator()
    result = orch.analyze_drugs(["warfarin", "aspirin"])
    assert result.pairs_analyzed == 1
    assert result.results[0].interaction_detected
    assert result.results[0].severity in ("Major", "Moderate", "Minor")


def test_parse_drugs():
    from utils.helpers import parse_drug_list

    assert parse_drug_list("Aspirin, Warfarin") == ["aspirin", "warfarin"]
