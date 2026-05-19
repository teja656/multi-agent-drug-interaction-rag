"""Hugging Face Spaces entry point."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from datasets.download_datasets import build_knowledge_base
from rag.build_index import build_index

build_knowledge_base()
build_index()

from frontend.app import build_ui

demo = build_ui()
