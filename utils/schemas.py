"""Pydantic schemas for API and agent communication."""
from typing import Any, Dict, List

from pydantic import BaseModel, Field


class DrugAnalysisRequest(BaseModel):
    drugs: List[str] = Field(..., min_length=1)
    include_pairs: bool = Field(default=True)


class EvidenceChunk(BaseModel):
    chunk_id: str = ""
    rank: int = 0
    text: str
    source: str
    source_raw: str = ""
    score: float
    drugs: List[str] = []
    relevant: bool = True


class AgentStepLog(BaseModel):
    agent: str
    role: str
    status: str = "completed"
    output: str
    details: Dict[str, Any] = Field(default_factory=dict)


class PairInteractionResult(BaseModel):
    drug_a: str
    drug_b: str
    interaction_detected: bool
    severity: str
    mechanism: str
    explanation_simple: str
    explanation_clinical: str
    evidence: List[EvidenceChunk]
    confidence: float
    confidence_rationale: str
    recommendations: List[str]
    verified: bool
    reasoning_chain: List[str]
    agent_logs: List[AgentStepLog] = Field(default_factory=list)


class AnalysisResponse(BaseModel):
    drugs: List[str]
    pairs_analyzed: int
    interactions_found: int
    results: List[PairInteractionResult]
    agent_trace: List[Dict[str, Any]]
    overall_summary: str
    disclaimer: str = (
        "For research and education only. Not medical advice. "
        "Consult a licensed healthcare professional before changing medications."
    )
