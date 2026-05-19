"""HTML builders with premium medical AI dashboard styling."""
from __future__ import annotations

import html
import sys
from pathlib import Path
from typing import List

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
    return f'<div class="med-dashboard">{inner}</div>'


def _e(v: object) -> str:
    return html.escape(str(v) if v is not None else "")


def severity_class(severity: str) -> str:
    return {
        "none": "sev-none",
        "minor": "sev-minor",
        "moderate": "sev-moderate",
        "major": "sev-major",
        "contraindicated": "sev-contra",
    }.get((severity or "none").lower(), "sev-none")


def severity_score(severity: str) -> int:
    return {
        "none": 12,
        "minor": 32,
        "moderate": 56,
        "major": 78,
        "contraindicated": 100,
    }.get((severity or "none").lower(), 24)


def confidence_bar_width(confidence: float) -> int:
    return max(8, min(100, int(confidence * 100)))


def build_stats_html(response: AnalysisResponse) -> str:
    verified = sum(1 for r in response.results if r.verified)
    drugs = ", ".join(d.title() for d in response.drugs)
    highest_severity = max((severity_score(r.severity) for r in response.results), default=0)
    risk_label = "Critical" if highest_severity >= 90 else "High" if highest_severity >= 65 else "Moderate" if highest_severity >= 40 else "Low"
    overview_confidence = confidence_bar_width(response.results[0].confidence if response.results else 0)
    inner = f"""
<div class="glass-panel overview-grid">
  <div class="metric-card">
    <span class="metric-title">Drug pairs analyzed</span>
    <span class="metric-value">{response.pairs_analyzed}</span>
    <p class="text-block">Comprehensive pairwise inference from the submitted medication list.</p>
  </div>
  <div class="metric-card">
    <span class="metric-title">Interactions detected</span>
    <span class="metric-value">{response.interactions_found}</span>
    <p class="text-block">Signals that require clinical attention and evidence review.</p>
  </div>
  <div class="metric-card">
    <span class="metric-title">Verified findings</span>
    <span class="metric-value">{verified}</span>
    <p class="text-block">Verified results based on multi-agent consensus.</p>
  </div>
  <div class="metric-card">
    <span class="metric-title">Medicines</span>
    <span class="metric-value">{len(response.drugs)}</span>
    <p class="text-block">Normalized drug list used for analysis.</p>
  </div>
  <div class="risk-panel">
    <div class="section-header"><h3>Risk & confidence overview</h3></div>
    <div class="risk-ring"><div class="inner-ring"><strong>{risk_label}</strong><small>{highest_severity}% severity index</small></div></div>
    <div class="conf-bar"><div class="conf-fill" style="width:{overview_confidence}%"></div></div>
    <p class="text-block">Primary confidence score for the top result and risk focus zone.</p>
  </div>
</div>
<div class="glass-panel">
  <h3>Clinical summary</h3>
  <p class="text-block"><strong>Drugs:</strong> {_e(drugs)}</p>
  <p class="text-block">{_e(response.overall_summary)}</p>
</div>"""
    return _wrap(inner)


def build_interaction_cards_html(response: AnalysisResponse) -> str:
    if not response.results:
        return _wrap('<div class="glass-panel"><div class="empty-state"><p>No interaction insights available yet.</p></div></div>')
    cards = ['<div class="glass-panel"><div class="section-header"><h3>Interaction Dashboard</h3><p class="text-block">Pair-level clinical risk summaries with severity, mechanism, and verification status.</p></div><div class="pair-grid">']
    for r in response.results:
        interaction_text = "Interaction detected" if r.interaction_detected else "No interaction found"
        cards.append(
            f'<article class="pair-card">'
            f'  <div class="pair-card-top">'
            f'    <div class="pair-title">{_e(r.drug_a.title())} + {_e(r.drug_b.title())}</div>'
            f'    <span class="severity-pill">{_e(r.severity.title())}</span>'
            f'  </div>'
            f'  <p class="text-block"><strong>Risk:</strong> {interaction_text}</p>'
            f'  <div class="highlight-box">{_e(r.mechanism)}</div>'
            f'  <p class="text-block"><strong>Patient-friendly:</strong> {_e(r.explanation_simple)}</p>'
            f'  <p class="text-block"><strong>Clinical details:</strong> {_e(r.explanation_clinical)}</p>'
            f'  <p class="text-block"><strong>Status:</strong> {"Verified" if r.verified else "Under review"}</p>'
            f'</article>'
        )
    cards.append('</div></div>')
    return _wrap(''.join(cards))


def build_xai_panel(response: AnalysisResponse) -> str:
    if not response.results:
        return _wrap('<div class="glass-panel"><div class="empty-state"><p>No explainable AI output available yet.</p></div></div>')
    blocks = ['<div class="glass-panel"><div class="section-header"><h3>Explainable AI Reasoning</h3><p class="text-block">Step-by-step agent reasoning, transparency, and clinical rationale for each pair.</p></div><div class="xai-grid">']
    for r in response.results:
        chain = ''.join(f'<li>{_e(s)}</li>' for s in r.reasoning_chain) or '<li>No reasoning chain available.</li>'
        blocks.append(
            f'<article class="xai-card">'
            f'  <div class="pair-title">{_e(r.drug_a.title())} + {_e(r.drug_b.title())}</div>'
            f'  <p class="text-block"><strong>Mechanism:</strong> {_e(r.mechanism)}</p>'
            f'  <p class="text-block"><strong>Clinical rationale:</strong> {_e(r.explanation_clinical)}</p>'
            f'  <p class="text-block"><strong>Confidence rationale:</strong> {_e(r.confidence_rationale)}</p>'
            f'  <div class="highlight-box"><strong>Reasoning chain</strong><ol>{chain}</ol></div>'
            f'</article>'
        )
    blocks.append('</div></div>')
    return _wrap(''.join(blocks))


def build_evidence_html(response: AnalysisResponse) -> str:
    if not response.results:
        return _wrap('<div class="glass-panel"><div class="empty-state"><p>No evidence retrieved yet.</p></div></div>')
    sec = ['<div class="glass-panel"><div class="section-header"><h3>Evidence & Document Trace</h3><p class="text-block">Expandable citation cards with similarity ranking and source validation.</p></div><div class="evidence-grid">']
    total = 0
    for r in response.results:
        if not r.evidence:
            sec.append(f'<article class="evidence-card"><div class="pair-title">{_e(r.drug_a.title())} + {_e(r.drug_b.title())}</div><p class="text-block">No evidence chunks were retrieved for this pair.</p></article>')
            continue
        for c in r.evidence:
            total += 1
            pct = int(c.score * 100)
            txt = c.text.strip() or 'No evidence text available.'
            sec.append(
                f'<article class="evidence-card">'
                f'  <div class="pair-card-top">'
                f'    <div class="pair-title">{_e(r.drug_a.title())} + {_e(r.drug_b.title())}</div>'
                f'    <span class="pair-chip">Source: {_e(c.source)}</span>'
                f'  </div>'
                f'  <div class="ev-meta">'
                f'    <span class="ev-tag ev-rank">Rank {c.rank}</span>'
                f'    <span class="ev-tag ev-score">Score {c.score:.3f}</span>'
                f'  </div>'
                f'  <div class="rank-row">'
                f'    <span class="rank-label">Similarity</span>'
                f'    <div class="rank-bar"><div class="rank-fill" style="width:{pct}%"></div></div>'
                f'    <span>{pct}%</span>'
                f'  </div>'
                f'  <div class="evidence-preview">{_e(txt)}</div>'
                f'</article>'
            )
    sec.append('</div>')
    sec.append(f'<p class="text-block">Total evidence chunks: {total}</p></div>')
    return _wrap(''.join(sec))


def build_confidence_html(response: AnalysisResponse) -> str:
    if not response.results:
        return _wrap('<div class="glass-panel"><div class="empty-state"><p>No confidence details available.</p></div></div>')
    bars = ['<div class="glass-panel"><div class="section-header"><h3>Confidence Analytics</h3><p class="text-block">Animated confidence bars and scoring context for each drug pair.</p></div><div class="analytics-grid">']
    for r in response.results:
        pct = confidence_bar_width(r.confidence)
        bars.append(
            f'<article class="metric-card">'
            f'  <span class="metric-title">{_e(r.drug_a.title())} + {_e(r.drug_b.title())}</span>'
            f'  <span class="metric-value">{pct}%</span>'
            f'  <div class="conf-bar"><div class="conf-fill" style="width:{pct}%"></div></div>'
            f'  <p class="text-block">{_e(r.confidence_rationale)}</p>'
            f'</article>'
        )
    bars.append('</div></div>')
    return _wrap(''.join(bars))


def build_recommendations_html(response: AnalysisResponse) -> str:
    if not response.results:
        return _wrap('<div class="glass-panel"><div class="empty-state"><p>No recommendations generated yet.</p></div></div>')
    blocks = ['<div class="glass-panel"><div class="section-header"><h3>Clinical Recommendations</h3><p class="text-block">Actionable guidance produced by the multi-agent pipeline.</p></div><div class="pair-grid">']
    for r in response.results:
        items = ''.join(f'<li>{_e(x)}</li>' for x in r.recommendations)
        blocks.append(
            f'<article class="pair-card">'
            f'  <div class="pair-title">{_e(r.drug_a.title())} + {_e(r.drug_b.title())}</div>'
            f'  <ul>{items}</ul>'
            f'</article>'
        )
    blocks.append('</div></div>')
    return _wrap(''.join(blocks))


def _timeline(result: PairInteractionResult) -> str:
    by = {log.agent: log for log in result.agent_logs}
    steps = []
    for i, name in enumerate(EXPECTED_AGENTS, 1):
        log = by.get(name)
        if log:
            steps.append(
                f'<li class="agent-step done">'
                f'  <div class="agent-icon">OK</div>'
                f'  <div class="agent-step-body"><strong>{_e(name)}</strong><p>{_e(log.output)}</p></div>'
                f'</li>'
            )
        else:
            steps.append(
                f'<li class="agent-step">'
                f'  <div class="agent-icon">{i}</div>'
                f'  <div class="agent-step-body"><strong>{_e(name)}</strong><p>Pending</p></div>'
                f'</li>'
            )
    return '<ul class="agent-timeline">' + ''.join(steps) + '</ul>'


def build_agent_monitor_html(response: AnalysisResponse) -> str:
    if not response.results:
        return _wrap('<div class="glass-panel"><div class="empty-state"><p>No agent activity available.</p></div></div>')
    parts = ['<div class="glass-panel"><div class="section-header"><h3>Agent Activity Monitor</h3><p class="text-block">Live workflow status, execution trace, and per-agent logs.</p></div>']
    for r in response.results:
        parts.append(
            f'<article class="agent-monitor-card">'
            f'  <div class="pair-title">{_e(r.drug_a.title())} + {_e(r.drug_b.title())}</div>'
            f'  {_timeline(r)}'
            f'</article>'
        )
    parts.append('</div>')
    return _wrap(''.join(parts))


def build_rag_viz_html(response: AnalysisResponse) -> str:
    if not response.results:
        return _wrap('<div class="glass-panel"><div class="empty-state"><p>No RAG similarity data available.</p></div></div>')
    parts = ['<div class="glass-panel"><div class="section-header"><h3>Similarity Analytics</h3><p class="text-block">Evidence ranking and similarity distribution for retrieved document chunks.</p></div><div class="analytics-grid">']
    for r in response.results:
        if not r.evidence:
            continue
        mx = max(c.score for c in r.evidence) or 1.0
        parts.append(f'<article class="rag-card"><div class="pair-title">{_e(r.drug_a.title())} + {_e(r.drug_b.title())}</div>')
        for c in r.evidence:
            score = int((c.score / mx) * 100)
            parts.append(
                f'<div class="rank-row">'
                f'  <span class="rank-label">Rank #{c.rank}</span>'
                f'  <div class="rank-bar"><div class="rank-fill" style="width:{score}%"></div></div>'
                f'  <span>{c.score:.3f}</span>'
                f'</div>'
            )
        parts.append('</article>')
    parts.append('</div></div>')
    return _wrap(''.join(parts))


def build_results_table(response: AnalysisResponse) -> List[List[str]]:
    return [
        [
            f"{r.drug_a} + {r.drug_b}",
            "Yes" if r.interaction_detected else "No",
            r.severity,
            f"{r.confidence:.0%}",
            "Yes" if r.verified else "No",
            (r.mechanism or "")[:80],
        ]
        for r in response.results
    ]


def empty_dashboard():
    e = _wrap('<div class="glass-panel"><div class="empty-state"><p>Run analysis to see results and populate interactive health analytics.</p></div></div>')
    return e, e, e, e, e, e, e, e, []


def build_dashboard(response: AnalysisResponse):
    return (
        build_stats_html(response),
        build_interaction_cards_html(response),
        build_xai_panel(response),
        build_evidence_html(response),
        build_confidence_html(response),
        build_recommendations_html(response),
        build_agent_monitor_html(response),
        build_rag_viz_html(response),
        build_results_table(response),
    )
