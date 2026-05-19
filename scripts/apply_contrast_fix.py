#!/usr/bin/env python3
"""Apply high-contrast theme and ui_builder. Run: python scripts/apply_contrast_fix.py"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

THEME_PATH = ROOT / "frontend" / "theme.py"
UI_PATH = ROOT / "frontend" / "ui_builder.py"

THEME_PATH.write_text(
    '''"""High-contrast medical dashboard theme for Gradio."""
MEDICAL_THEME_CSS = """
:root {
  --text-primary: #1E293B;
  --text-secondary: #334155;
  --text-muted: #475569;
  --bg-main: #F8FAFC;
  --bg-card: #FFFFFF;
  --border: #CBD5E1;
  --success: #16A34A;
  --warning: #EA580C;
  --danger: #DC2626;
  --shadow: 0 4px 20px rgba(15, 23, 42, 0.08);
}

.gradio-container {
  font-family: 'Segoe UI', Inter, system-ui, sans-serif !important;
  max-width: 1280px !important;
  margin: 0 auto !important;
  background: var(--bg-main) !important;
  color: var(--text-primary) !important;
}

.gradio-container label,
.gradio-container .label-wrap span,
.gradio-container p,
.gradio-container .markdown,
.gradio-container .prose {
  color: var(--text-primary) !important;
}

.gradio-container input, .gradio-container textarea {
  color: var(--text-primary) !important;
  background: #FFFFFF !important;
  border-color: var(--border) !important;
}

.gradio-container button.primary {
  background: linear-gradient(135deg, #1565c0, #00897b) !important;
  color: #FFFFFF !important;
  border: none !important;
  font-weight: 600 !important;
}

.gradio-container .tabs button { color: var(--text-secondary) !important; font-weight: 600 !important; }
.gradio-container .tabs button.selected { color: #1565c0 !important; }

.gradio-container table { color: var(--text-primary) !important; background: var(--bg-card) !important; border: 1px solid var(--border) !important; }
.gradio-container table th { background: #E2E8F0 !important; color: var(--text-primary) !important; font-weight: 600 !important; }
.gradio-container table td { color: var(--text-secondary) !important; border-top: 1px solid var(--border) !important; }

.med-dashboard { color: var(--text-primary); font-size: 0.95rem; line-height: 1.6; }
.med-dashboard p, .med-dashboard li, .med-dashboard blockquote { color: var(--text-secondary) !important; line-height: 1.65 !important; margin: 0.5rem 0 !important; }
.med-dashboard h3, .med-dashboard h4, .med-dashboard .pair-title { color: var(--text-primary) !important; font-weight: 700 !important; }
.med-dashboard strong, .med-dashboard .med-label { color: var(--text-primary) !important; font-weight: 600 !important; }
.med-dashboard .med-muted { color: var(--text-muted) !important; }
.med-dashboard ol, .med-dashboard ul { color: var(--text-secondary) !important; }

.med-dashboard-header { background: linear-gradient(135deg, #0a3d62, #1565c0, #00897b); color: #fff; padding: 2rem 2.5rem; border-radius: 16px; margin: 0.5rem 0 1.25rem; box-shadow: var(--shadow); }
.med-dashboard-header h1 { margin: 0 0 0.35rem; font-size: 1.65rem; color: #FFFFFF !important; }
.med-dashboard-header .subtitle { margin: 0; color: #E2E8F0 !important; }
.med-badge { background: rgba(255,255,255,0.2); color: #FFFFFF !important; padding: 0.35rem 0.85rem; border-radius: 999px; font-size: 0.8rem; border: 1px solid rgba(255,255,255,0.35); margin-right: 0.35rem; }

.glass-card { background: var(--bg-card); border: 1px solid var(--border); border-radius: 14px; padding: 1.25rem 1.5rem; margin-bottom: 1rem; box-shadow: var(--shadow); }
.glass-card h3 { color: var(--text-primary) !important; font-weight: 700; margin: 0 0 0.85rem; }
.pair-card { border: 1px solid var(--border); border-radius: 14px; padding: 1.25rem; margin-bottom: 1rem; background: var(--bg-card); }
.pair-title { font-size: 1.1rem; font-weight: 700; color: var(--text-primary) !important; margin-bottom: 0.75rem; }
.text-block { color: var(--text-secondary) !important; line-height: 1.65; margin: 0.45rem 0; font-size: 0.95rem; }

.stats-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(140px, 1fr)); gap: 0.75rem; }
.stat-box { background: var(--bg-card); border: 1px solid var(--border); border-radius: 12px; padding: 1rem; text-align: center; }
.stat-box .val { font-size: 1.5rem; font-weight: 700; color: #1565c0 !important; }
.stat-box .lbl { font-size: 0.72rem; color: var(--text-muted) !important; font-weight: 600; text-transform: uppercase; }

.sev-badge, .risk-badge { display: inline-block; padding: 0.3rem 0.75rem; border-radius: 8px; font-weight: 700; font-size: 0.82rem; margin-right: 0.35rem; }
.sev-none { background: #DCFCE7; color: #166534 !important; }
.sev-minor { background: #FEF9C3; color: #854D0E !important; }
.sev-moderate { background: #FFEDD5; color: #9A3412 !important; }
.sev-major { background: #FEE2E2; color: #991B1B !important; }
.sev-contra { background: #FCE7F3; color: #831843 !important; }
.risk-yes { background: #FEE2E2; color: #DC2626 !important; }
.risk-no { background: #DCFCE7; color: #16A34A !important; }
.status-verified { color: #16A34A !important; font-weight: 600; }
.status-unverified { color: #EA580C !important; font-weight: 600; }

.conf-wrap { margin: 0.85rem 0; }
.conf-label { display: flex; justify-content: space-between; color: var(--text-primary) !important; font-weight: 600; margin-bottom: 0.4rem; }
.conf-bar-bg { height: 16px; background: #E2E8F0; border-radius: 999px; overflow: hidden; border: 1px solid var(--border); }
.conf-bar-fill { height: 100%; background: linear-gradient(90deg, #16A34A, #1565c0); border-radius: 999px; }
.conf-low .conf-bar-fill { background: linear-gradient(90deg, #DC2626, #EA580C); }
.conf-mid .conf-bar-fill { background: linear-gradient(90deg, #EA580C, #1565c0); }
.conf-rationale { color: var(--text-muted) !important; font-size: 0.9rem; }

.evidence-scroll { max-height: 520px; overflow-y: auto; }
.evidence-item { background: #F8FAFC; border: 1px solid var(--border); border-left: 4px solid #1565c0; border-radius: 10px; margin-bottom: 0.75rem; }
.evidence-item summary { cursor: pointer; padding: 0.9rem 1rem; font-weight: 600; color: var(--text-primary) !important; list-style: none; }
.evidence-body { padding: 0 1rem 1rem; }
.ev-meta { display: flex; flex-wrap: wrap; gap: 0.45rem; margin-bottom: 0.65rem; }
.ev-tag { background: #E0F2FE; color: #0C4A6E !important; padding: 0.25rem 0.55rem; border-radius: 6px; font-weight: 600; font-size: 0.78rem; }
.ev-score { background: #D1FAE5; color: #065F46 !important; }
.ev-rank { background: #EDE9FE; color: #5B21B6 !important; }
.med-quote { color: var(--text-secondary) !important; border-left: 4px solid #94A3B8; padding: 0.5rem 0 0.5rem 0.85rem; margin: 0; background: #fff; line-height: 1.65; }

.agent-timeline { list-style: none; padding: 0; margin: 0; }
.agent-step { display: flex; gap: 0.75rem; padding: 0.7rem 0; border-bottom: 1px solid var(--border); }
.agent-icon { width: 34px; height: 34px; border-radius: 50%; background: #1565c0; color: #fff !important; display: flex; align-items: center; justify-content: center; font-weight: 700; font-size: 0.72rem; flex-shrink: 0; }
.agent-step.done .agent-icon { background: #16A34A; }
.agent-step-body strong { color: var(--text-primary) !important; }
.agent-step-body p { color: var(--text-muted) !important; font-size: 0.88rem; margin: 0.25rem 0 0 !important; }

.sim-bar-row { display: flex; align-items: center; gap: 0.5rem; margin: 0.4rem 0; color: var(--text-secondary) !important; font-size: 0.85rem; }
.sim-bar { flex: 1; height: 10px; background: #E2E8F0; border-radius: 4px; overflow: hidden; }
.sim-fill { height: 100%; background: #1565c0; }

.med-footer { text-align: center; padding: 1.5rem; color: var(--text-muted) !important; }
.empty-state { text-align: center; padding: 2rem; color: var(--text-muted) !important; }
.input-panel label { font-weight: 600 !important; color: var(--text-primary) !important; }

@media (prefers-color-scheme: dark) {
  :root { --text-primary: #F1F5F9; --text-secondary: #CBD5E1; --text-muted: #94A3B8; --bg-main: #0F172A; --bg-card: #1E293B; --border: #475569; }
  .gradio-container { background: var(--bg-main) !important; }
  .gradio-container input, .gradio-container textarea { background: #1E293B !important; }
  .evidence-item { background: #0F172A; }
  .med-quote { background: #1E293B; }
}
"""
''',
    encoding="utf-8",
)

ui_text = '''"""HTML builders with high-contrast medical dashboard styling."""
from __future__ import annotations

import html
import sys
from pathlib import Path
from typing import List, Tuple

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from utils.schemas import AnalysisResponse, PairInteractionResult

EXPECTED_AGENTS = [
    "RetrievalAgent", "InteractionDetectionAgent", "ExplanationAgent",
    "VerificationAgent", "ConfidenceScoringAgent", "RecommendationAgent",
]
RESULTS_HEADERS = ["Pair", "Interaction", "Severity", "Confidence", "Verified", "Mechanism"]


def _wrap(inner: str) -> str:
    return f'<motion.div class="med-dashboard">{inner}</motion.div>'


def _e(v: object) -> str:
    return html.escape(str(v) if v is not None else "")


def _p(label: str, value: str, extra_class: str = "text-block") -> str:
    return f'<p class="{extra_class}"><span class="med-label">{_e(label)}</span> {value}</p>'


def severity_class(severity: str) -> str:
    return {"none": "sev-none", "minor": "sev-minor", "moderate": "sev-moderate",
            "major": "sev-major", "contraindicated": "sev-contra"}.get(
        (severity or "none").lower(), "sev-none")


def confidence_bar_class(c: float) -> str:
    if c < 0.45:
        return "conf-wrap conf-low"
    if c < 0.7:
        return "conf-wrap conf-mid"
    return "conf-wrap"


def build_stats_html(response: AnalysisResponse) -> str:
    verified = sum(1 for r in response.results if r.verified)
    drugs = ", ".join(d.title() for d in response.drugs)
    inner = f"""
<div class="glass-card"><h3>Analysis Overview</h3>
<div class="stats-grid">
  <div class="stat-box"><motion.div class="val">{response.pairs_analyzed}</motion.div><motion.div class="lbl">Pairs</motion.div></motion.div>
  <div class="stat-box"><motion.div class="val">{response.interactions_found}</motion.div><motion.div class="lbl">Interactions</motion.div></motion.div>
  <div class="stat-box"><motion.div class="val">{len(response.drugs)}</motion.div><motion.div class="lbl">Drugs</motion.div></motion.div>
  <motion.div class="stat-box"><motion.div class="val">{verified}</motion.div><motion.div class="lbl">Verified</motion.div></motion.div>
</motion.div>
<p class="text-block"><span class="med-label">Drugs:</span> {_e(drugs)}</p>
<p class="text-block">{_e(response.overall_summary)}</p></motion.div>"""
    return _wrap(inner.replace("<motion.", "<").replace("</motion.", "</"))


def build_interaction_cards_html(response: AnalysisResponse) -> str:
    if not response.results:
        return _wrap('<motion.div class="empty-state"><p>No results.</p></motion.div>').replace("<motion.", "<").replace("</motion.", "</")
    parts = ['<motion.div class="glass-card"><h3>Interaction Results</h3>']
    for r in response.results:
        risk = "risk-yes" if r.interaction_detected else "risk-no"
        lbl = "Interaction Detected" if r.interaction_detected else "No Interaction"
        ver = '<span class="status-verified">Verified</span>' if r.verified else '<span class="status-unverified">Not verified</span>'
        parts.append(
            f'<article class="pair-card"><motion.div class="pair-title">{_e(r.drug_a.title())} + {_e(r.drug_b.title())}</motion.div>'
            f'<span class="sev-badge {severity_class(r.severity)}">{_e(r.severity)}</span>'
            f'<span class="risk-badge {risk}">{lbl}</span> {ver}'
            + _p("Mechanism:", _e(r.mechanism))
            + _p("Patient-friendly:", _e(r.explanation_simple))
            + f'<p class="text-block"><span class="med-label">Clinical:</span> {_e(r.explanation_clinical)}</p>'
            + "</article>"
        )
    parts.append("</motion.div>")
    return _wrap("".join(parts).replace("<motion.", "<").replace("</motion.", "</"))


def build_xai_panel(response: AnalysisResponse) -> str:
    blocks = ['<motion.div class="glass-card"><h3>Explainable AI</h3>']
    for r in response.results:
        chain = "".join(f"<li>{_e(s)}</li>" for s in r.reasoning_chain) or "<li>No steps</li>"
        blocks.append(
            f'<article class="pair-card"><motion.div class="pair-title">{_e(r.drug_a.title())} + {_e(r.drug_b.title())}</motion.div>'
            + _p("Why it happens:", _e(r.mechanism))
            + _p("Simple explanation:", _e(r.explanation_simple))
            + _p("Clinical explanation:", _e(r.explanation_clinical))
            + _p("Confidence rationale:", _e(r.confidence_rationale))
            + f'<h4 class="med-label" style="margin-top:1rem">Reasoning chain</h4><ol>{chain}</ol></article>'
        )
    blocks.append("</motion.div>")
    return _wrap("".join(blocks).replace("<motion.", "<").replace("</motion.", "</"))


def build_evidence_html(response: AnalysisResponse) -> str:
    sec = ['<motion.div class="glass-card"><h3>Retrieved Evidence (RAG)</h3><motion.div class="evidence-scroll">']
    total = 0
    for r in response.results:
        sec.append(f'<h4 class="pair-title" style="font-size:1rem">{_e(r.drug_a.title())} + {_e(r.drug_b.title())}</h4>')
        if not r.evidence:
            sec.append('<p class="med-muted">No chunks retrieved.</p>')
            continue
        for c in r.evidence:
            total += 1
            txt = c.text.strip() or "No text"
            sec.append(
                f'<details class="evidence-item" open><summary>Rank #{c.rank} &mdash; {_e(c.source)} (similarity {c.score:.3f})</summary>'
                f'<motion.div class="evidence-body"><motion.div class="ev-meta">'
                f'<span class="ev-tag ev-rank">Rank {c.rank}</span>'
                f'<span class="ev-tag ev-score">Score {c.score:.3f}</span>'
                f'<span class="ev-tag">Source: {_e(c.source)}</span></motion.div>'
                f'<blockquote class="med-quote">{_e(txt)}</blockquote></motion.div></details>'
            )
    sec.append(f'</motion.div><p class="med-muted">Total chunks: {total}</p></motion.div>')
    return _wrap("".join(sec).replace("<motion.", "<").replace("</motion.", "</"))


def build_confidence_html(response: AnalysisResponse) -> str:
    bars = ['<motion.div class="glass-card"><h3>Confidence Scores</h3>']
    for r in response.results:
        pct = max(0, min(100, int(r.confidence * 100)))
        bars.append(
            f'<article class="pair-card"><motion.div class="pair-title">{_e(r.drug_a.title())} + {_e(r.drug_b.title())}</motion.div>'
            f'<motion.div class="{confidence_bar_class(r.confidence)}">'
            f'<motion.div class="conf-label"><span>Model confidence</span><span><strong>{pct}%</strong></span></motion.div>'
            f'<motion.div class="conf-bar-bg"><motion.div class="conf-bar-fill" style="width:{pct}%"></motion.div></motion.div></motion.div>'
            f'<p class="conf-rationale">{_e(r.confidence_rationale)}</p></article>'
        )
    bars.append("</motion.div>")
    return _wrap("".join(bars).replace("<motion.", "<").replace("</motion.", "</"))


def build_recommendations_html(response: AnalysisResponse) -> str:
    blocks = ['<motion.div class="glass-card"><h3>Recommendations</h3>']
    for r in response.results:
        items = "".join(f"<li>{_e(x)}</li>" for x in r.recommendations)
        blocks.append(
            f'<article class="pair-card"><motion.div class="pair-title">{_e(r.drug_a.title())} + {_e(r.drug_b.title())}</motion.div>'
            f'<ul>{items}</ul></article>'
        )
    blocks.append("</motion.div>")
    return _wrap("".join(blocks).replace("<motion.", "<").replace("</motion.", "</"))


def _timeline(result: PairInteractionResult) -> str:
    by = {log.agent: log for log in result.agent_logs}
    steps = []
    for i, name in enumerate(EXPECTED_AGENTS, 1):
        log = by.get(name)
        if log:
            steps.append(
                f'<li class="agent-step done"><motion.div class="agent-icon">OK</motion.div>'
                f'<motion.div class="agent-step-body"><strong>{_e(name)}</strong>'
                f'<p>{_e(log.output)}</p></motion.div></li>'
            )
        else:
            steps.append(
                f'<li class="agent-step"><motion.div class="agent-icon">{i}</motion.div>'
                f'<motion.div class="agent-step-body"><strong>{_e(name)}</strong><p>Pending</p></motion.div></li>'
            )
    return '<ul class="agent-timeline">' + "".join(steps) + "</ul>"


def build_agent_monitor_html(response: AnalysisResponse) -> str:
    parts = ['<motion.div class="glass-card"><h3>Multi-Agent Monitor</h3>']
    for r in response.results:
        parts.append(f'<article class="pair-card"><motion.div class="pair-title">{_e(r.drug_a.title())} + {_e(r.drug_b.title())}</motion.div>{_timeline(r)}</article>')
    parts.append("</motion.div>")
    return _wrap("".join(parts).replace("<motion.", "<").replace("</motion.", "</"))


def build_rag_viz_html(response: AnalysisResponse) -> str:
    parts = ['<motion.div class="glass-card"><h3>RAG Similarity</h3>']
    for r in response.results:
        if not r.evidence:
            continue
        mx = max(c.score for c in r.evidence) or 1.0
        parts.append(f'<h4 class="pair-title" style="font-size:1rem">{_e(r.drug_a.title())} + {_e(r.drug_b.title())}</h4>')
        for c in r.evidence:
            w = int((c.score / mx) * 100)
            parts.append(
                f'<motion.div class="sim-bar-row"><span>#{c.rank}</span><motion.div class="sim-bar">'
                f'<motion.div class="sim-fill" style="width:{w}%"></motion.div></motion.div><span>{c.score:.3f}</span></motion.div>'
            )
    parts.append("</motion.div>")
    return _wrap("".join(parts).replace("<motion.", "<").replace("</motion.", "</"))


def build_results_table(response: AnalysisResponse) -> List[List[str]]:
    return [[f"{r.drug_a} + {r.drug_b}", "Yes" if r.interaction_detected else "No", r.severity,
             f"{r.confidence:.0%}", "Yes" if r.verified else "No", (r.mechanism or "")[:80]]
            for r in response.results]


def empty_dashboard():
    e = _wrap('<motion.div class="empty-state"><p>Run analysis to see results.</p></motion.div>').replace("<motion.", "<").replace("</motion.", "</")
    return e, e, e, e, e, e, e, e, []


def build_dashboard(response: AnalysisResponse):
    return (
        build_stats_html(response), build_interaction_cards_html(response),
        build_xai_panel(response), build_evidence_html(response),
        build_confidence_html(response), build_recommendations_html(response),
        build_agent_monitor_html(response), build_rag_viz_html(response),
        build_results_table(response),
    )
'''
ui_text = ui_text.replace("<motion.div", "<div").replace("</motion.div>", "</div>")
UI_PATH.write_text(ui_text, encoding="utf-8")

print("Wrote", THEME_PATH)
print("Wrote", UI_PATH)
