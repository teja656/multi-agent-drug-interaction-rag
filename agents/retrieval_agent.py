"""Retrieval Agent — searches vector DB for relevant medical evidence."""
from __future__ import annotations

from agents.base import AgentContext, BaseAgent
from rag.retriever import DrugInteractionRetriever


class RetrievalAgent(BaseAgent):
    name = "RetrievalAgent"
    role = "Medical Knowledge Retriever"
    goal = "Retrieve evidence-backed documents for drug pairs from the vector knowledge base."

    def __init__(self, retriever: DrugInteractionRetriever | None = None):
        self.retriever = retriever or DrugInteractionRetriever()

    def run(self, ctx: AgentContext) -> AgentContext:
        chunks = self.retriever.retrieve_for_pair(ctx.drug_a, ctx.drug_b)
        if not chunks:
            chunks = self.retriever.retrieve_general([ctx.drug_a, ctx.drug_b])
        ctx.evidence = chunks
        top = chunks[0].get("score", 0.0) if chunks else 0.0
        self.log(
            ctx,
            f"Retrieved {len(chunks)} ranked evidence chunk(s). Top similarity: {top:.3f}",
            {"chunk_count": len(chunks), "top_score": top},
        )
        return ctx
