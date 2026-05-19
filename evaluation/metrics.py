"""Evaluation metrics for publication-oriented benchmarking."""
from __future__ import annotations

from typing import Dict, List, Tuple


def precision_recall_f1(y_true: List[bool], y_pred: List[bool]) -> Dict[str, float]:
    tp = sum(1 for t, p in zip(y_true, y_pred) if t and p)
    fp = sum(1 for t, p in zip(y_true, y_pred) if not t and p)
    fn = sum(1 for t, p in zip(y_true, y_pred) if t and not p)
    precision = tp / (tp + fp) if (tp + fp) else 0.0
    recall = tp / (tp + fn) if (tp + fn) else 0.0
    f1 = 2 * precision * recall / (precision + recall) if (precision + recall) else 0.0
    return {"precision": precision, "recall": recall, "f1": f1}


def severity_accuracy(y_true: List[str], y_pred: List[str]) -> float:
    correct = sum(1 for t, p in zip(y_true, y_pred) if t.lower() == p.lower())
    return correct / len(y_true) if y_true else 0.0


def faithfulness_score(verified_flags: List[bool]) -> float:
    """Fraction of positive predictions with explicit evidence support."""
    if not verified_flags:
        return 0.0
    return sum(verified_flags) / len(verified_flags)


def mean_confidence(confidences: List[float]) -> float:
    return sum(confidences) / len(confidences) if confidences else 0.0


def run_demo_evaluation(orchestrator) -> Dict[str, float]:
    """Run on bundled gold pairs for demo metrics."""
    gold: List[Tuple[List[str], bool, str]] = [
        (["warfarin", "aspirin"], True, "Major"),
        (["sertraline", "tramadol"], True, "Major"),
        (["acetaminophen", "vitamin c"], False, "None"),
        (["lisinopril", "potassium"], True, "Moderate"),
    ]
    y_true, y_pred, sev_true, sev_pred, verified, confs = [], [], [], [], [], []
    for drugs, true_int, true_sev in gold:
        resp = orchestrator.analyze_drugs(drugs)
        r = resp.results[0]
        y_true.append(true_int)
        y_pred.append(r.interaction_detected)
        sev_true.append(true_sev)
        sev_pred.append(r.severity)
        verified.append(r.verified)
        confs.append(r.confidence)

    metrics = precision_recall_f1(y_true, y_pred)
    metrics["severity_accuracy"] = severity_accuracy(sev_true, sev_pred)
    metrics["faithfulness"] = faithfulness_score(verified)
    metrics["mean_confidence"] = mean_confidence(confs)
    return metrics
