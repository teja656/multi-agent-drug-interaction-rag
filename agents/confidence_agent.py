"""Confidence Scoring Agent — explains confidence level."""
from __future__ import annotations

from agents.base import AgentContext, BaseAgent


class ConfidenceScoringAgent(BaseAgent):
    name = "ConfidenceScoringAgent"
    role = "Uncertainty Quantification Analyst"
    goal = "Assign calibrated confidence scores with transparent rationale."

    def run(self, ctx: AgentContext) -> AgentContext:
        if not ctx.interaction_detected:
            ctx.confidence = 0.75
            ctx.confidence_rationale = "High confidence in 'no known interaction' only within indexed knowledge; not exhaustive."
            self.log(ctx, f"Confidence={ctx.confidence:.2f}")
            return ctx

        base = 0.35
        if ctx.evidence:
            base += min(0.35, ctx.evidence[0].get("score", 0) * 0.4)
            base += min(0.15, len(ctx.evidence) * 0.03)
        if ctx.verified:
            base += 0.2
        else:
            base -= 0.15
        if ctx.mechanism and len(ctx.mechanism) > 20:
            base += 0.08
        if ctx.severity in ("Major", "Contraindicated"):
            base += 0.05

        ctx.confidence = round(min(0.95, max(0.15, base)), 2)
        parts = []
        if ctx.verified:
            parts.append("evidence explicitly mentions the drug pair")
        else:
            parts.append("evidence is indirect (semantic match only)")
        if ctx.evidence:
            parts.append(f"top retrieval score={ctx.evidence[0].get('score', 0):.2f}")
        ctx.confidence_rationale = "; ".join(parts) + f" → confidence {ctx.confidence:.0%}"

        self.log(ctx, ctx.confidence_rationale, {"confidence": ctx.confidence})
        return ctx
