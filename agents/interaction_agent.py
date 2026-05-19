"""Interaction Detection Agent — determines interaction and severity."""
from __future__ import annotations

import re

from agents.base import AgentContext, BaseAgent
from utils.config import settings
from utils.helpers import normalize_drug_name


class InteractionDetectionAgent(BaseAgent):
    name = "InteractionDetectionAgent"
    role = "Clinical Interaction Analyst"
    goal = "Detect drug-drug interactions and classify severity from retrieved evidence."

    SEVERITY_ORDER = {
        "none": 0,
        "minor": 1,
        "moderate": 2,
        "major": 3,
        "contraindicated": 4,
    }

    def run(self, ctx: AgentContext) -> AgentContext:
        a, b = normalize_drug_name(ctx.drug_a), normalize_drug_name(ctx.drug_b)
        best_severity = "None"
        mechanism = ""
        clinical = ""
        detected = False

        for chunk in ctx.evidence:
            meta = chunk.get("metadata", {})
            da = normalize_drug_name(str(meta.get("drug_a", "")))
            db = normalize_drug_name(str(meta.get("drug_b", "")))
            text = (chunk.get("text") or "").lower()
            score = chunk.get("score", 0)

            pair_match = (
                (da == a and db == b)
                or (da == b and db == a)
                or (a in text and b in text)
            )
            if not pair_match and score < 0.4:
                continue

            sev = self._extract_severity(chunk, text)
            sev_key = sev.lower()
            if self.SEVERITY_ORDER.get(sev_key, 0) >= self.SEVERITY_ORDER.get(best_severity.lower(), 0):
                if self.SEVERITY_ORDER.get(sev_key, 0) > 0 or pair_match:
                    best_severity = sev.capitalize() if sev_key != "contraindicated" else "Contraindicated"
                    mechanism = (
                        meta.get("mechanism")
                        or chunk.get("mechanism_hint")
                        or self._extract_mechanism(text)
                    )
                    clinical = (chunk.get("text") or "")[:600]
                    detected = True

        if not detected and ctx.evidence:
            top = ctx.evidence[0]
            if top.get("score", 0) >= settings.similarity_threshold or top.get("relevant"):
                detected = True
                best_severity = str(top.get("severity_hint") or "Minor").capitalize()
                clinical = top.get("text", "")[:600]
                mechanism = top.get("mechanism_hint") or self._extract_mechanism(clinical.lower())

        if detected and not mechanism.strip():
            mechanism = "Combined pharmacodynamic or pharmacokinetic effects may increase adverse event risk."

        if detected and not clinical.strip():
            clinical = ctx.evidence[0].get("text", "") if ctx.evidence else ""

        ctx.interaction_detected = detected
        ctx.severity = best_severity if detected else "None"
        ctx.mechanism = mechanism.strip()
        ctx.clinical_explanation = clinical.strip()
        self.log(
            ctx,
            f"Interaction={'Yes' if detected else 'No'}, Severity={ctx.severity}",
            {"mechanism": ctx.mechanism[:120]},
        )
        return ctx

    def _extract_severity(self, chunk: dict, text: str) -> str:
        hint = chunk.get("severity_hint") or chunk.get("metadata", {}).get("severity")
        if hint:
            return str(hint)
        for level in ["contraindicated", "major", "moderate", "minor"]:
            if level in text:
                return level
        m = re.search(r"severity[:\s]+(\w+)", text)
        return m.group(1) if m else "minor"

    def _extract_mechanism(self, text: str) -> str:
        m = re.search(r"mechanism[:\s]+([^.]+)", text)
        if m:
            return m.group(1).strip()
        if "because" in text:
            parts = text.split("because", 1)
            if len(parts) > 1:
                return parts[1].split(".")[0].strip()[:200]
        return "See retrieved clinical evidence for pharmacological overlap."
