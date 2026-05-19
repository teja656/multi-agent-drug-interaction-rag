"""Multi-agent orchestrator (sequential crew pipeline)."""
from __future__ import annotations

import itertools
from typing import Any, Dict, List

from agents.base import AgentContext
from agents.confidence_agent import ConfidenceScoringAgent
from agents.explanation_agent import ExplanationAgent
from agents.interaction_agent import InteractionDetectionAgent
from agents.recommendation_agent import RecommendationAgent
from agents.retrieval_agent import RetrievalAgent
from agents.verification_agent import VerificationAgent
from utils.helpers import parse_drug_list
from utils.schemas import AgentStepLog, AnalysisResponse, EvidenceChunk, PairInteractionResult


class MultiAgentOrchestrator:
    """Retrieval → Interaction → Explanation → Verification → Confidence → Recommendation"""

    def __init__(self):
        self.retrieval = RetrievalAgent()
        self.interaction = InteractionDetectionAgent()
        self.explanation = ExplanationAgent()
        self.verification = VerificationAgent()
        self.confidence = ConfidenceScoringAgent()
        self.recommendation = RecommendationAgent()
        self.agents = [
            self.retrieval,
            self.interaction,
            self.explanation,
            self.verification,
            self.confidence,
            self.recommendation,
        ]

    def analyze_pair(self, drug_a: str, drug_b: str) -> PairInteractionResult:
        ctx = AgentContext(drug_a=drug_a, drug_b=drug_b)
        for agent in self.agents:
            ctx = agent.run(ctx)

        evidence = [
            EvidenceChunk(
                chunk_id=str(e.get("chunk_id", f"chunk_{i}")),
                rank=int(e.get("rank", i + 1)),
                text=(e.get("text") or "").strip(),
                source=e.get("source", "Medical Literature"),
                source_raw=e.get("source_raw", ""),
                score=round(float(e.get("score", 0)), 4),
                drugs=[d for d in e.get("drugs", []) if d],
                relevant=bool(e.get("relevant", True)),
            )
            for i, e in enumerate(ctx.evidence)
        ]

        agent_logs = [
            AgentStepLog(
                agent=log.get("agent", ""),
                role=log.get("role", ""),
                status="completed",
                output=log.get("output", ""),
                details=log.get("details", {}),
            )
            for log in ctx.agent_logs
        ]

        return PairInteractionResult(
            drug_a=drug_a,
            drug_b=drug_b,
            interaction_detected=ctx.interaction_detected,
            severity=ctx.severity,
            mechanism=ctx.mechanism or "Not specified in retrieved evidence.",
            explanation_simple=ctx.simple_explanation,
            explanation_clinical=ctx.clinical_explanation or "No clinical narrative available.",
            evidence=evidence,
            confidence=ctx.confidence,
            confidence_rationale=ctx.confidence_rationale or "Confidence computed from retrieval and verification signals.",
            recommendations=ctx.recommendations or ["Consult a healthcare professional for personalized advice."],
            verified=ctx.verified,
            reasoning_chain=ctx.reasoning_chain,
            agent_logs=agent_logs,
        )

    def analyze_drugs(self, drug_input: str | List[str]) -> AnalysisResponse:
        drugs = parse_drug_list(drug_input) if isinstance(drug_input, str) else list(drug_input)
        if len(drugs) < 2:
            raise ValueError("Enter at least two drug names separated by commas.")

        pairs = list(itertools.combinations(drugs, 2))
        results = [self.analyze_pair(a, b) for a, b in pairs]
        found = sum(1 for r in results if r.interaction_detected)

        agent_trace = [
            {
                "pair": f"{r.drug_a} + {r.drug_b}",
                "reasoning_chain": r.reasoning_chain,
                "agent_logs": [log.model_dump() for log in r.agent_logs],
            }
            for r in results
        ]

        return AnalysisResponse(
            drugs=drugs,
            pairs_analyzed=len(pairs),
            interactions_found=found,
            results=results,
            agent_trace=agent_trace,
            overall_summary=self._build_summary(drugs, results, found),
        )

    def _build_summary(self, drugs: List[str], results: List[PairInteractionResult], found: int) -> str:
        if found == 0:
            return (
                f"Analyzed {len(results)} pair(s) among {', '.join(drugs)}: "
                "no strong interactions found in the knowledge base."
            )
        severe = [r for r in results if r.interaction_detected and r.severity in ("Major", "Contraindicated")]
        if severe:
            pairs = ", ".join(f"{r.drug_a.title()}+{r.drug_b.title()}" for r in severe)
            return f"WARNING: {found} interaction(s) detected. High-priority pairs: {pairs}. Seek clinical review."
        return f"Found {found} interaction(s) across {len(results)} pair(s). Review details below."
