"""Central configuration for the drug interaction RAG system."""
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_DIR = PROJECT_ROOT / "datasets" / "processed"
RAW_DIR = PROJECT_ROOT / "datasets" / "raw"
VECTOR_STORE_DIR = PROJECT_ROOT / "data" / "vector_store"
KNOWLEDGE_FILE = DATA_DIR / "knowledge_base.jsonl"

EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
TOP_K_RETRIEVAL = 8
# Minimum score for agents to treat a chunk as supporting evidence
SIMILARITY_THRESHOLD = 0.25
# UI always shows top-K chunks regardless of score
DISPLAY_ALL_RETRIEVED = True

LLM_MODEL_NAME = "google/flan-t5-small"
USE_LLM = False  # template explanations are faster and more reliable for demo
MAX_NEW_TOKENS = 256

MIN_CONFIDENCE = 0.3
SEVERITY_LEVELS = ["None", "Minor", "Moderate", "Major", "Contraindicated"]

SOURCE_LABELS = {
    "curated_clinical_literature": "Clinical Knowledge Base",
    "pubmed_open_access_sample": "PubMed (Open Access)",
    "drugbank_open": "DrugBank Open Data",
    "unknown": "Medical Literature",
}


class Settings:
    project_root = PROJECT_ROOT
    data_dir = DATA_DIR
    raw_dir = RAW_DIR
    vector_store_dir = VECTOR_STORE_DIR
    knowledge_file = KNOWLEDGE_FILE
    embedding_model = EMBEDDING_MODEL
    top_k = TOP_K_RETRIEVAL
    similarity_threshold = SIMILARITY_THRESHOLD
    display_all_retrieved = DISPLAY_ALL_RETRIEVED
    llm_model_name = LLM_MODEL_NAME
    use_llm = USE_LLM
    max_new_tokens = MAX_NEW_TOKENS
    min_confidence = MIN_CONFIDENCE
    severity_levels = SEVERITY_LEVELS
    source_labels = SOURCE_LABELS


settings = Settings()
