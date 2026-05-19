"""Explanation Agent — plain-language explainable output."""
from __future__ import annotations

from agents.base import AgentContext, BaseAgent
from models.llm import LocalLLM
from utils.config import settings


class ExplanationAgent(BaseAgent):
    name = "ExplanationAgent"
    role = "Patient-Friendly Medical Explainer"
    goal = "Translate clinical findings into simple, understandable language."

    def run(self, ctx: AgentContext) -> AgentContext:
        if not ctx.interaction_detected:
            ctx.simple_explanation = (
                f"No strong interaction was found between **{ctx.drug_a.title()}** and "
                f"**{ctx.drug_b.title()}** in the indexed knowledge base. "
                f"This does not guarantee safety — always confirm with a pharmacist or physician."
            )
            self.log(ctx, "Generated no-interaction explanation.")
            return ctx

        generated = ""
        if settings.use_llm:
            llm = LocalLLM.get_instance()
            prompt = (
                f"Explain simply: {ctx.drug_a} and {ctx.drug_b}, severity {ctx.severity}, "
                f"mechanism {ctx.mechanism}. Clinical: {ctx.clinical_explanation[:280]}"
            )
            generated = llm.generate(prompt)

        ctx.simple_explanation = generated if len(generated) > 25 else self._template_explain(ctx)
        self.log(ctx, "Produced plain-language explanation.")
        return ctx

    def _template_explain(self, ctx: AgentContext) -> str:
        severity_plain = {
            "Minor": "a mild concern that may require monitoring",
            "Moderate": "a moderate concern requiring caution",
            "Major": "a serious concern that needs medical review",
            "Contraindicated": "a strong reason to avoid combining these drugs",
        }.get(ctx.severity, "a potential concern")

        return (
            f"When **{ctx.drug_a.title()}** is taken with **{ctx.drug_b.title()}**, there is {severity_plain}. "
            f"**Why it happens:** {ctx.mechanism} "
            f"**What to do:** Speak with your healthcare provider before continuing both medicines together."
        )
