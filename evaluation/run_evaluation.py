#!/usr/bin/env python3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from agents.orchestrator import MultiAgentOrchestrator
from evaluation.metrics import run_demo_evaluation


def main():
    orch = MultiAgentOrchestrator()
    metrics = run_demo_evaluation(orch)
    print("=== Evaluation Metrics (demo gold set) ===")
    for k, v in metrics.items():
        print(f"  {k}: {v:.3f}")


if __name__ == "__main__":
    main()
