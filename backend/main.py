"""FastAPI backend for drug interaction multi-agent RAG system."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from agents.orchestrator import MultiAgentOrchestrator
from utils.schemas import AnalysisResponse, DrugAnalysisRequest

app = FastAPI(
    title="Multi-Agent Drug Interaction RAG API",
    description="Explainable drug-drug interaction detection with RAG and multi-agent collaboration.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

orchestrator: MultiAgentOrchestrator | None = None


@app.on_event("startup")
def startup():
    global orchestrator
    orchestrator = MultiAgentOrchestrator()


@app.get("/health")
def health():
    return {"status": "ok", "service": "drug-interaction-rag"}


@app.post("/analyze", response_model=AnalysisResponse)
def analyze(request: DrugAnalysisRequest):
    if orchestrator is None:
        raise HTTPException(503, "Orchestrator not initialized")
    try:
        return orchestrator.analyze_drugs(request.drugs)
    except ValueError as e:
        raise HTTPException(400, str(e)) from e


@app.get("/analyze")
def analyze_get(drugs: str):
    """GET /analyze?drugs=warfarin,aspirin"""
    if orchestrator is None:
        raise HTTPException(503, "Orchestrator not initialized")
    from utils.helpers import parse_drug_list

    drug_list = parse_drug_list(drugs)
    try:
        return orchestrator.analyze_drugs(drug_list)
    except ValueError as e:
        raise HTTPException(400, str(e)) from e
