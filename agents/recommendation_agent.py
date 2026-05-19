"""Recommendation Agent — safer actions and precautions."""
from __future__ import annotations

from agents.base import AgentContext, BaseAgent


class RecommendationAgent(BaseAgent):
    name = "RecommendationAgent"
    role = "Clinical Safety Advisor"
    goal = "Suggest precautions and safer alternatives based on severity."

    def run(self, ctx: AgentContext) -> AgentContext:
        recs: list[str] = []
        if not ctx.interaction_detected:
            recs = [
                "No interaction detected in indexed sources; continue routine medication review.",
                "Inform your clinician of all prescription, OTC, and herbal products.",
                "Use a certified drug interaction checker for medications not in this knowledge base.",
            ]
        else:
            recs.append("Consult a physician or pharmacist before continuing both medications together.")
            if ctx.severity in ("Major", "Contraindicated"):
                recs.extend([
                    "Discuss alternative therapy or dose adjustment under direct medical supervision.",
                    "Seek urgent care if you notice bleeding, chest pain, severe dizziness, or confusion.",
                    "Do not start, stop, or change doses without professional guidance.",
                ])
            elif ctx.severity == "Moderate":
                recs.extend([
                    "Schedule follow-up to monitor labs or vital signs if clinically indicated.",
                    "Watch for new or worsening side effects during the first weeks of combined use.",
                ])
            else:
                recs.append("Minor interaction: often manageable with timing separation or periodic monitoring.")
            if not ctx.verified:
                recs.append("Evidence match is indirect — validate with DrugBank, PubMed, or clinical references.")
            if ctx.mechanism:
                recs.append(f"Clinical talking point: {ctx.mechanism[:220]}")

        ctx.recommendations = recs
        self.log(ctx, f"Generated {len(recs)} safety recommendation(s).")
        return ctx
