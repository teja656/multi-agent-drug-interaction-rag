# Multi-Agent Explainable Drug Interaction Detection System using RAG

Publication-oriented, **100% free**, beginner-friendly research project for drug-drug interaction (DDI) analysis using **multi-agent AI**, **RAG (FAISS + SentenceTransformers)**, and a **Gradio** UI. Runs on Google Colab free tier and local CPU.

> **Disclaimer:** Educational/research use only. Not medical advice. Always consult licensed healthcare professionals.

## Features

- Multi-drug input and pairwise interaction analysis
- 6 collaborative agents (Retrieval, Detection, Explanation, Verification, Confidence, Recommendation)
- Evidence-backed RAG responses with explainability (chunks + reasoning chain)
- Severity classification and confidence scoring
- FastAPI backend + Gradio frontend
- Free datasets: curated interactions, PubMed samples, DrugBank/TWOSIDES hooks

## Architecture

`
User -> Gradio UI / FastAPI -> MultiAgentOrchestrator
  -> RetrievalAgent (FAISS)
  -> InteractionDetectionAgent
  -> ExplanationAgent (FLAN-T5 optional)
  -> VerificationAgent (hallucination reduction)
  -> ConfidenceScoringAgent
  -> RecommendationAgent
`

## Quick Start (Local)

`ash
cd multi-agent-drug-interaction-rag
python -m venv venv
# Windows: venv\Scripts\activate
pip install -r requirements.txt
python run.py
`

Open http://127.0.0.1:7860

### API mode

`ash
python run.py --api
# GET http://127.0.0.1:8000/analyze?drugs=warfarin,aspirin
`

## Google Colab

1. Upload project folder or clone repo
2. Open 
otebooks/Colab_Setup.ipynb
3. Run all cells (installs deps, builds index, launches Gradio)

## Project Structure

`
project/
├── agents/           # 6 agents + orchestrator
├── rag/              # FAISS, embeddings, retriever
├── backend/          # FastAPI
├── frontend/         # Gradio UI
├── datasets/         # download + processed KB
├── models/           # local HuggingFace LLM
├── evaluation/       # metrics
├── research_paper/   # IEEE-style draft
├── notebooks/        # Colab
├── run.py
└── requirements.txt
`

## Example Inputs

| Drugs | Expected |
|-------|----------|
| warfarin, aspirin | Major interaction |
| sertraline, tramadol | Major (serotonin syndrome risk) |
| lisinopril, potassium | Moderate hyperkalemia risk |

## Evaluation (demo gold set)

`ash
python evaluation/run_evaluation.py
`

Metrics: precision, recall, F1, severity accuracy, faithfulness, mean confidence.

## Datasets

`ash
python datasets/download_datasets.py
python rag/build_index.py
`

Optional: place DrugBank open CSV at datasets/raw/drugbank_open_vocabulary.csv

## Deployment

See DEPLOYMENT.md and pp_hf.py for Hugging Face Spaces.

## Research Novelty

1. **Multi-agent collaboration** for specialized clinical sub-tasks
2. **Verification agent** grounding predictions in retrieved evidence
3. **Explainable AI** via evidence chunks and agent reasoning chains
4. **RAG-first** medical reasoning without paid LLM APIs

## Tech Stack (Free)

| Component | Tool |
|-----------|------|
| Agents | Custom CrewAI-style pipeline |
| RAG | FAISS + sentence-transformers |
| LLM | google/flan-t5-small (CPU) |
| API | FastAPI |
| UI | Gradio |

## License

MIT — use for academic projects; verify clinical data licenses separately for DrugBank/TWOSIDES.
