#!/usr/bin/env python3
"""Main entry: setup (optional), Gradio UI, or FastAPI."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))


def setup():
    print("=== Building knowledge base ===")
    from datasets.download_datasets import build_knowledge_base

    build_knowledge_base()
    print("=== Building FAISS index ===")
    from rag.build_index import build_index

    build_index()
    print("Setup complete.")


def ensure_index():
    from utils.config import settings

    if not (settings.vector_store_dir / "faiss.index").exists():
        print("Index not found — running first-time setup...")
        setup()


def main():
    parser = argparse.ArgumentParser(description="Drug Interaction Multi-Agent RAG")
    parser.add_argument("--api", action="store_true", help="Run FastAPI on :8000")
    parser.add_argument("--setup-only", action="store_true", help="Build KB + FAISS only")
    parser.add_argument("--port", type=int, default=7860, help="Gradio port")
    args = parser.parse_args()

    if args.setup_only:
        setup()
        return

    ensure_index()

    if args.api:
        import uvicorn

        print("API: http://127.0.0.1:8000/docs")
        uvicorn.run("backend.main:app", host="0.0.0.0", port=8000)
    else:
        from frontend.app import build_ui

        print(f"UI: http://127.0.0.1:{args.port}")
        build_ui().launch(server_name="0.0.0.0", server_port=args.port)


if __name__ == "__main__":
    main()
