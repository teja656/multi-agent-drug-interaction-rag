"""Verification Agent — cross-checks evidence to reduce hallucination."""
from __future__ import annotations

from agents.base import AgentContext, BaseAgent
from utils.helpers import normalize_drug_name


class VerificationAgent(BaseAgent):
    name = "VerificationAgent"
    role = "Evidence Verification Specialist"
    goal = "Verify that conclusions are supported by retrieved documents."

    def run(self, ctx: AgentContext) -> AgentContext:
        if not ctx.interaction_detected:
            ctx.verified = True
            ctx.verification_notes = "No interaction claimed; verification passed."
            self.log(ctx, ctx.verification_notes)
            return ctx

        a, b = normalize_drug_name(ctx.drug_a), normalize_drug_name(ctx.drug_b)
        supported = 0
        for chunk in ctx.evidence:
            text = chunk.get("text", "").lower()
            meta = chunk.get("metadata", {})
            da, db = normalize_drug_name(str(meta.get("drug_a", ""))), normalize_drug_name(str(meta.get("drug_b", "")))
            if (da == a and db == b) or (da == b and db == a) or (a in text and b in text):
                supported += 1

        if supported >= 1 and ctx.evidence[0].get("score", 0) >= 0.4:
            ctx.verified = True
            ctx.verification_notes = f"Verified: {supported} evidence chunk(s) explicitly mention this pair."
        else:
            ctx.verified = False
            ctx.verification_notes = (
                "Weak evidence: interaction inferred from semantic similarity only. "
                "Downgrade confidence and seek clinical confirmation."
            )
            if ctx.severity in ("Major", "Contraindicated"):
                ctx.severity = "Moderate"

        self.log(ctx, ctx.verification_notes, {"supported_chunks": supported, "verified": ctx.verified})
        return ctx
