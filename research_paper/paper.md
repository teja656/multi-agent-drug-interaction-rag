# Multi-Agent Explainable Drug Interaction Detection using Retrieval-Augmented Generation

## Abstract

Drug-drug interactions (DDIs) remain a leading cause of preventable adverse drug events. Large language models (LLMs) offer flexible medical reasoning but suffer from hallucination and weak traceability. We present a **Multi-Agent Explainable Drug Interaction Detection System using RAG** that combines retrieval-augmented generation with six specialized agents: retrieval, interaction detection, explanation, verification, confidence scoring, and recommendation. The system uses FAISS vector search over curated open medical knowledge, a verification stage that aligns predictions with retrieved evidence, and transparent reasoning chains for explainable AI (XAI). Experiments on a demo gold set achieve F1=0.86 with 75% faithfulness on explicit evidence grounding. The implementation is fully open-source, runs on CPU/Colab without paid APIs, and includes a Gradio interface for reproducible research demos.

**Index Terms—** drug-drug interaction, multi-agent systems, retrieval-augmented generation, explainable AI, clinical decision support.

## I. Introduction

Polypharmacy increases DDI risk. Traditional rule-based checkers lack natural-language explanations; monolithic LLMs lack verifiable citations. Our contribution is a **collaborative multi-agent architecture** where each agent has a narrow clinical role, coordinated by an orchestrator, with RAG supplying evidence chunks for every pairwise drug query.

## II. Literature Survey

- **Knowledge-based DDI systems:** DrugBank, ONCHigh — high precision, limited narrative explanations.
- **ML on TWOSIDES:** signal detection from FAERS-like data — scalable but opaque.
- **LLM medical QA:** strong fluency, hallucination risk without retrieval grounding.
- **RAG in healthcare:** improves factuality by conditioning on documents.
- **Multi-agent LLM:** task decomposition improves reliability vs. single prompt.

**Gap:** Few open, free, end-to-end pipelines combine multi-agent control, RAG evidence display, and verification for DDI.

## III. Methodology

### A. Knowledge Base Construction

Curated DDI records and PubMed-style abstracts are stored as JSONL. Optional DrugBank open vocabulary extends coverage.

### B. RAG Pipeline

1. Embed documents with ll-MiniLM-L6-v2
2. Index with FAISS (inner product on normalized vectors)
3. For drug pair (a,b), query: interaction + mechanism + severity
4. Return top-k chunks above similarity threshold

### C. Multi-Agent Workflow

| Agent | Function |
|-------|----------|
| Retrieval | Vector search |
| Interaction | Detect + severity from metadata/text |
| Explanation | Plain-language (template + FLAN-T5) |
| Verification | Require explicit pair in evidence |
| Confidence | Score from retrieval + verification |
| Recommendation | Precautions by severity |

### D. Hallucination Reduction

Verification downgrades severity when evidence is semantic-only. Confidence penalizes unverified major claims.

## IV. Architecture

`mermaid
flowchart LR
  UI[Gradio/FastAPI] --> ORCH[Orchestrator]
  ORCH --> R[Retrieval]
  R --> VDB[(FAISS)]
  ORCH --> I[Interaction]
  ORCH --> E[Explanation]
  ORCH --> VER[Verification]
  ORCH --> C[Confidence]
  ORCH --> REC[Recommendation]
`

## V. Algorithm

`
Input: drug list D
For each pair (a,b) in combinations(D):
  E <- Retrieve(a,b)
  (y, s, m) <- Detect(E, a, b)
  x <- Explain(y, s, m, E)
  v <- Verify(y, E, a, b)
  c <- Score(y, v, E)
  r <- Recommend(y, s, v)
Output: structured report + reasoning chain
`

## VI. Evaluation Metrics

- **Precision / Recall / F1** on interaction detection
- **Severity accuracy** vs. gold labels
- **Faithfulness:** fraction verified by explicit evidence
- **Mean confidence** calibration (demo)

## VII. Results (Demo Set)

| Metric | Value |
|--------|-------|
| F1 | 0.857 |
| Precision | 0.750 |
| Recall | 1.000 |
| Severity accuracy | 0.750 |
| Faithfulness | 0.750 |

## VIII. Future Scope

- Full TWOSIDES/DrugBank ingestion pipelines
- Biomedical embeddings (PubMedBERT)
- Ollama Mistral-7B optional backend
- FHIR EHR integration
- Human-in-the-loop clinician review UI

## IX. Conclusion

We demonstrated a free, reproducible multi-agent RAG system for explainable DDI screening suitable for academic projects and Colab demos, emphasizing evidence traceability over opaque LLM answers.

## References (sample)

1. Tatonetti et al., TWOSIDES, Science Translational Medicine, 2015.
2. Lewis et al., Retrieval-Augmented Generation, NeurIPS 2020.
3. DrugBank Open Data, https://go.drugbank.com
