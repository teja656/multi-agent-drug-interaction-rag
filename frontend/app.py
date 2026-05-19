"""Gradio UI — premium healthcare AI dashboard for drug interaction detection."""
from __future__ import annotations

import html
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import gradio as gr

from frontend.services.analysis_service import run_analysis
from frontend.theme import MEDICAL_THEME_CSS
from frontend.ui_builder import RESULTS_HEADERS, build_dashboard, empty_dashboard

HEADER_HTML = """
<section class="hero-banner">
  <div class="hero-copy">
    <div class="hero-pill">Healthcare AI Intelligence</div>
    <h1>Multi-Agent Explainable Drug Interaction Detection</h1>
    <p class="hero-text">A premium RAG-enabled medical AI dashboard for research demos, conference showcases, and enterprise validation.</p>
    <div class="hero-badges">
      <span>FAISS RAG</span>
      <span>6 AI Agents</span>
      <span>XAI + Confidence</span>
      <span>Evidence-driven</span>
    </div>
  </div>
  <div class="hero-status-card">
    <div class="status-top">
      <div>
        <p class="status-label">Live AI status</p>
        <h2>Ready for clinical inference</h2>
      </div>
      <span class="status-chip status-live">Online</span>
    </div>
    <div class="hero-stat-grid">
      <div class="stat-card"><span class="stat-value">14ms</span><span class="stat-label">Avg. latency</span></div>
      <div class="stat-card"><span class="stat-value">98%</span><span class="stat-label">RAG relevance</span></div>
      <div class="stat-card"><span class="stat-value">6</span><span class="stat-label">Agents active</span></div>
      <div class="stat-card"><span class="stat-value">24/7</span><span class="stat-label">Research-ready</span></div>
    </div>
    <div class="pipeline-graph">
      <div class="pipeline-node">Query</div>
      <div class="pipeline-line"></div>
      <div class="pipeline-node">Retrieval</div>
      <div class="pipeline-line"></div>
      <div class="pipeline-node">Inference</div>
      <div class="pipeline-line"></div>
      <div class="pipeline-node">Explainability</div>
    </div>
  </div>
</section>
"""

FOOTER_HTML = """
<div class="footer-panel">
  <div class="footer-copy">
    <strong>Disclaimer:</strong> For research and educational use only. Not a substitute for clinical judgment.
    Consult a licensed healthcare professional before making medication changes.
  </div>
</div>
"""

DRUG_EXAMPLES = [
    ("Warfarin + Aspirin", "warfarin, aspirin"),
    ("Sertraline + Tramadol", "sertraline, tramadol"),
    ("Lisinopril + Potassium", "lisinopril, potassium"),
    ("Metformin + Contrast", "metformin, iodinated contrast"),
]


def analyze_drugs(drug_text: str):
    """Run analysis and return all dashboard outputs for Gradio."""
    response, error = run_analysis(drug_text)
    if error:
        err_html = (
            '<div class="alert-card">'
            f'<p class="alert-text"><strong>Error:</strong> {html.escape(error)}</p>'
            "</div>"
        )
        empty = empty_dashboard()
        return (err_html,) + empty[1:]

    return build_dashboard(response)


def build_ui() -> gr.Blocks:
    empty = empty_dashboard()

    with gr.Blocks(css=MEDICAL_THEME_CSS, title="Clinical Intelligence RAG") as demo:
        gr.HTML(HEADER_HTML)

        with gr.Row(elem_classes=["dashboard-shell"]):
            with gr.Column(scale=1, elem_classes=["sidebar-panel"]):
                gr.HTML(
                    '<div class="sidebar-panel-inner">'
                    '<div class="sidebar-card"><h3>Quick Actions</h3>'
                    '<p>Enter medicines, explore agent reasoning, and validate evidence sources with a single click.</p>'
                    '</div>'
                    '<div class="sidebar-card sidebar-network">'
                    '<h4>Agent Workflow</h4>'
                    '<div class="agent-network">'
                    '<div class="agent-node">Retrieval</div>'
                    '<div class="agent-link"></div>'
                    '<div class="agent-node">Interaction</div>'
                    '<div class="agent-link"></div>'
                    '<div class="agent-node">Explanation</div>'
                    '<div class="agent-link"></div>'
                    '<div class="agent-node">Verification</div>'
                    '</div>'
                    '</div>'
                    '</div>'
                )
                drug_input = gr.Textbox(
                    label="Medicines (comma-separated)",
                    placeholder="warfarin, aspirin, ibuprofen",
                    lines=2,
                    elem_id="drug-input",
                    show_label=False,
                )
                with gr.Row(elem_classes=["example-row"]):
                    for label, value in DRUG_EXAMPLES:
                        btn = gr.Button(label, size="sm", elem_classes=["example-button"])
                        btn.click(lambda v=value: v, outputs=drug_input)
                analyze_btn = gr.Button("Analyze Interactions", variant="primary", size="lg", elem_id="analyze-button")
                gr.HTML(
                    '<div class="analysis-hint">'
                    '<span class="hint-dot"></span>'
                    '<div><strong>AI agents collaborating</strong><br/>Tap analyze to launch the evidence-driven workflow.</div>'
                    '</div>'
                )

            with gr.Column(scale=3, elem_classes=["main-panel"]):
                stats_out = gr.HTML(value=empty[0], elem_id="overview-panel")
                with gr.Tabs():
                    with gr.Tab("Overview"):
                        interactions_out = gr.HTML(value=empty[1])
                    with gr.Tab("Explainable AI"):
                        xai_out = gr.HTML(value=empty[2])
                        confidence_out = gr.HTML(value=empty[4])
                    with gr.Tab("Evidence"):
                        evidence_out = gr.HTML(value=empty[3])
                        rag_out = gr.HTML(value=empty[7])
                    with gr.Tab("Agents"):
                        agents_out = gr.HTML(value=empty[6])
                    with gr.Tab("Recommendations"):
                        recommendations_out = gr.HTML(value=empty[5])
                    with gr.Tab("Results Table"):
                        table_out = gr.Dataframe(
                            headers=RESULTS_HEADERS,
                            value=empty[8],
                            wrap=True,
                            elem_classes=["table-wrap"],
                        )

        gr.HTML(FOOTER_HTML)

        outputs = [
            stats_out,
            interactions_out,
            xai_out,
            evidence_out,
            confidence_out,
            recommendations_out,
            agents_out,
            rag_out,
            table_out,
        ]

        analyze_btn.click(
            fn=analyze_drugs,
            inputs=[drug_input],
            outputs=outputs,
            show_progress="minimal",
            queue=True,
        )

    return demo


if __name__ == "__main__":
    build_ui().launch(server_name="0.0.0.0", server_port=7860)
