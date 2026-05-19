"""High-fidelity medical AI dashboard theme for Gradio."""
MEDICAL_THEME_CSS = """
:root {
  --text-primary: #F8FAFC;
  --text-secondary: #CBD5E1;
  --text-muted: #94A3B8;
  --bg-main: #0F172A;
  --bg-surface: rgba(15, 23, 42, 0.84);
  --bg-card: rgba(255, 255, 255, 0.12);
  --bg-panel: rgba(15, 23, 42, 0.72);
  --border: rgba(148, 163, 184, 0.24);
  --accent: #06B6D4;
  --accent-strong: #2563EB;
  --success: #22C55E;
  --warning: #F59E0B;
  --danger: #EF4444;
  --shadow: 0 30px 80px rgba(15, 23, 42, 0.18);
}

* {
  box-sizing: border-box;
}

.gradio-container {
  font-family: 'Inter', 'Segoe UI', system-ui, sans-serif !important;
  background: radial-gradient(circle at top left, rgba(6, 182, 212, 0.18), transparent 22%),
              radial-gradient(circle at bottom right, rgba(37, 99, 235, 0.18), transparent 18%),
              linear-gradient(180deg, #07141F 0%, #0F172A 100%) !important;
  color: var(--text-primary) !important;
  max-width: 1500px !important;
  margin: 0 auto !important;
  padding: 1.25rem 1rem 2rem !important;
}

.gradio-container .gr-row {
  gap: 1.25rem !important;
}

.gradio-container label,
.gradio-container .label-wrap span,
.gradio-container p,
.gradio-container .markdown,
.gradio-container .prose,
.gradio-container .output_text {
  color: var(--text-primary) !important;
}

.gradio-container input,
.gradio-container textarea,
.gradio-container textarea:focus,
.gradio-container input:focus {
  background: rgba(255, 255, 255, 0.08) !important;
  border: 1px solid rgba(255, 255, 255, 0.16) !important;
  color: var(--text-primary) !important;
  box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.08);
}

.gradio-container textarea {
  min-height: 120px !important;
}

.gradio-container button.primary {
  background: linear-gradient(135deg, #2563EB, #06B6D4) !important;
  color: #FFFFFF !important;
  border: 1px solid rgba(255,255,255,0.18) !important;
  box-shadow: 0 18px 32px rgba(6, 182, 212, 0.16) !important;
  transition: transform 180ms ease, box-shadow 180ms ease !important;
}
.gradio-container button.primary:hover {
  transform: translateY(-2px) !important;
  box-shadow: 0 22px 42px rgba(6, 182, 212, 0.22) !important;
}

.gradio-container .tabs button {
  color: var(--text-muted) !important;
  font-weight: 700 !important;
  letter-spacing: 0.01em;
}
.gradio-container .tabs button.selected {
  color: #FFFFFF !important;
}
.gradio-container .tabs {
  background: rgba(255, 255, 255, 0.06) !important;
  border: 1px solid rgba(255,255,255,0.12) !important;
  border-radius: 16px !important;
}

.gradio-container .dataframe {
  background: rgba(255,255,255,0.08) !important;
  border: 1px solid rgba(255,255,255,0.12) !important;
  border-radius: 18px !important;
}

.gradio-container table th,
.gradio-container table td {
  border-color: rgba(255,255,255,0.08) !important;
}

.gradio-container table th {
  background: rgba(255,255,255,0.08) !important;
  color: var(--text-primary) !important;
}

.gradio-container table td {
  color: var(--text-secondary) !important;
}

.hero-banner {
  display: grid;
  grid-template-columns: 1.5fr 1fr;
  gap: 1.5rem;
  padding: 1.75rem;
  margin-bottom: 1.5rem;
}
.hero-copy {
  padding: 1.75rem 2rem;
  background: rgba(255,255,255,0.08);
  border: 1px solid rgba(255,255,255,0.12);
  border-radius: 24px;
  backdrop-filter: blur(18px);
  box-shadow: var(--shadow);
}
.hero-pill {
  display: inline-flex;
  align-items: center;
  gap: 0.4rem;
  color: #D9FDE4;
  background: rgba(34, 197, 94, 0.16);
  padding: 0.5rem 0.85rem;
  border-radius: 999px;
  font-size: 0.82rem;
  margin-bottom: 1rem;
}
.hero-copy h1 {
  margin: 0;
  font-size: clamp(2rem, 3vw, 3.1rem);
  line-height: 1.02;
  background: linear-gradient(90deg, #FFFFFF, #93C5FD);
  -webkit-background-clip: text;
  color: transparent;
}
.hero-text {
  margin: 1rem 0 1.5rem;
  max-width: 680px;
  color: var(--text-muted);
  font-size: 1.05rem;
}
.hero-badges {
  display: flex;
  flex-wrap: wrap;
  gap: 0.75rem;
}
.hero-badges span {
  color: #FFFFFF;
  background: rgba(255,255,255,0.08);
  border: 1px solid rgba(255,255,255,0.1);
  border-radius: 999px;
  padding: 0.75rem 1rem;
  font-size: 0.9rem;
}

.hero-status-card {
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  padding: 1.75rem;
  border-radius: 24px;
  background: rgba(255,255,255,0.08);
  border: 1px solid rgba(255,255,255,0.12);
  box-shadow: var(--shadow);
}
.status-top {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  gap: 1rem;
}
.status-label {
  margin: 0 0 0.25rem;
  color: var(--text-muted);
  font-size: 0.88rem;
}
.hero-status-card h2 {
  margin: 0;
  font-size: 1.35rem;
}
.status-chip {
  display: inline-flex;
  align-items: center;
  gap: 0.35rem;
  padding: 0.75rem 1rem;
  border-radius: 999px;
  font-weight: 700;
  font-size: 0.95rem;
}
.status-live {
  background: rgba(34, 197, 94, 0.18);
  color: #D9FDE4;
}

.hero-stat-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 0.85rem;
  margin: 1.5rem 0;
}
.stat-card {
  background: rgba(255,255,255,0.04);
  border: 1px solid rgba(255,255,255,0.08);
  border-radius: 18px;
  padding: 1rem 1.15rem;
}
.stat-value {
  display: block;
  font-size: 1.55rem;
  color: #FFFFFF;
  font-weight: 700;
}
.stat-label {
  display: block;
  color: var(--text-muted);
  margin-top: 0.35rem;
}

.pipeline-graph {
  display: grid;
  grid-template-columns: repeat(7, minmax(0, 1fr));
  align-items: center;
  gap: 0.5rem;
}
.pipeline-node {
  grid-column: span 1;
  padding: 0.85rem 1rem;
  border-radius: 16px;
  text-align: center;
  background: rgba(255,255,255,0.08);
  color: #FFFFFF;
  font-size: 0.9rem;
  font-weight: 700;
}
.pipeline-line {
  height: 2px;
  background: linear-gradient(90deg, rgba(6,182,212,0.9), rgba(37,99,235,0.4));
  border-radius: 999px;
  grid-column: span 1;
}

.dashboard-shell {
  display: grid;
  grid-template-columns: 1fr 2.15fr;
  gap: 1.5rem;
  align-items: start;
}

.sidebar-panel,
.main-panel {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.sidebar-panel-inner,
.sidebar-card,
.sidebar-network {
  background: rgba(255,255,255,0.08);
  border: 1px solid rgba(255,255,255,0.12);
  border-radius: 24px;
  padding: 1.35rem;
  backdrop-filter: blur(20px);
  box-shadow: var(--shadow);
}

.sidebar-card h3,
.sidebar-card h4 {
  margin: 0 0 0.85rem;
}

.agent-network {
  display: grid;
  grid-template-columns: repeat(5, minmax(0, 1fr));
  align-items: center;
  gap: 0.5rem;
}
.agent-node {
  padding: 0.75rem 0.85rem;
  border-radius: 16px;
  text-align: center;
  color: #FFFFFF;
  background: linear-gradient(135deg, rgba(6,182,212,0.24), rgba(37,99,235,0.42));
  font-size: 0.95rem;
  font-weight: 700;
}
.agent-link {
  height: 2px;
  background: rgba(255,255,255,0.12);
  border-radius: 999px;
}

.example-row {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 0.75rem;
}
.example-button {
  font-size: 0.85rem !important;
  border-radius: 16px !important;
  padding: 0.9rem 1rem !important;
}

.analysis-hint {
  display: grid;
  grid-template-columns: auto 1fr;
  gap: 0.85rem;
  align-items: center;
  background: rgba(255,255,255,0.06);
  border: 1px solid rgba(255,255,255,0.12);
  border-radius: 18px;
  padding: 1rem 1.1rem;
}
.hint-dot {
  width: 12px;
  height: 12px;
  border-radius: 999px;
  background: radial-gradient(circle, #06B6D4, #2563EB);
  box-shadow: 0 0 16px rgba(6,182,212,0.45);
}

.glass-panel {
  background: rgba(255,255,255,0.08);
  border: 1px solid rgba(255,255,255,0.14);
  border-radius: 24px;
  padding: 1.5rem;
  box-shadow: var(--shadow);
  backdrop-filter: blur(18px);
}

.section-header {
  display: flex;
  justify-content: space-between;
  gap: 1rem;
  align-items: flex-start;
  margin-bottom: 1rem;
}

.section-header h3 {
  margin: 0;
  font-size: 1.35rem;
}

.overview-grid,
.pair-grid,
.xai-grid,
.evidence-grid,
.analytics-grid {
  display: grid;
  gap: 1rem;
}

.overview-grid {
  grid-template-columns: 1fr 0.95fr;
}

.pair-grid,
.xai-grid,
.evidence-grid,
.analytics-grid {
  grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
}

.pair-card,
.metric-card,
.evidence-card,
.xai-card,
.agent-monitor-card,
.rag-card {
  background: rgba(255,255,255,0.08);
  border: 1px solid rgba(255,255,255,0.12);
  border-radius: 22px;
  padding: 1.35rem;
  box-shadow: inset 0 0 0 1px rgba(255,255,255,0.02), 0 18px 38px rgba(15,23,42,0.08);
}

.metric-card {
  display: grid;
  gap: 0.55rem;
}
.metric-card .metric-title {
  color: var(--text-muted);
  letter-spacing: 0.04em;
  font-size: 0.82rem;
}
.metric-card .metric-value {
  font-size: 2rem;
  font-weight: 700;
  color: #FFFFFF;
}

.pair-card {
  border: 1px solid rgba(255,255,255,0.12);
}

.pair-card-top {
  display: flex;
  flex-wrap: wrap;
  gap: 0.75rem;
  align-items: center;
  justify-content: space-between;
}

.pair-title {
  font-size: 1rem;
  font-weight: 800;
  margin: 0;
}

.pair-chip,
.pair-pill,
.severity-pill,
.risk-pill {
  display: inline-flex;
  align-items: center;
  gap: 0.4rem;
  padding: 0.55rem 0.85rem;
  border-radius: 999px;
  font-size: 0.82rem;
  font-weight: 700;
}

.pair-chip {
  background: rgba(255,255,255,0.08);
  border: 1px solid rgba(255,255,255,0.12);
}

.severity-pill {
  background: rgba(239, 68, 68, 0.12);
  color: #FECACA;
}

.risk-pill {
  background: rgba(34,197,94,0.12);
  color: #D9FDE4;
}

.pair-card p,
.xai-card p,
.evidence-card p,
.agent-monitor-card p {
  margin: 0.75rem 0 0;
  color: var(--text-secondary);
  line-height: 1.65;
}

.highlight-box {
  border-left: 3px solid rgba(6,182,212,0.65);
  padding-left: 0.95rem;
  margin-top: 1rem;
  color: var(--text-secondary);
}

.risk-panel {
  display: grid;
  gap: 1rem;
}

.risk-ring {
  width: 180px;
  height: 180px;
  border-radius: 50%;
  background: conic-gradient(
    rgba(239, 68, 68, 0.82) 0% 30%,
    rgba(245, 158, 11, 0.82) 30% 60%,
    rgba(34, 197, 94, 0.82) 60% 100%
  );
  display: grid;
  place-items: center;
  margin: 0 auto;
  box-shadow: inset 0 0 0 1px rgba(255,255,255,0.08);
}

.risk-ring .inner-ring {
  width: 130px;
  height: 130px;
  border-radius: 50%;
  background: rgba(15,23,42,0.95);
  display: grid;
  place-items: center;
  text-align: center;
}

.risk-ring strong {
  display: block;
  font-size: 1.65rem;
  color: #FFFFFF;
}

.risk-ring small {
  display: block;
  color: var(--text-muted);
  font-size: 0.88rem;
}

.conf-bar {
  width: 100%;
  height: 14px;
  border-radius: 999px;
  background: rgba(255,255,255,0.08);
  overflow: hidden;
  margin-top: 0.75rem;
}
.conf-fill {
  height: 100%;
  border-radius: 999px;
  background: linear-gradient(90deg, #06B6D4, #2563EB);
  transition: width 0.8s ease;
}

.evidence-card details summary {
  cursor: pointer;
  font-weight: 700;
  color: #FFFFFF;
  margin-bottom: 0.75rem;
}

details summary::-webkit-details-marker {
  display:none;
}

.ev-meta {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
  margin-bottom: 1rem;
}

.ev-tag {
  background: rgba(6,182,212,0.12);
  color: #CFFAFE;
  padding: 0.4rem 0.8rem;
  border-radius: 999px;
  font-size: 0.82rem;
}

.evidence-preview {
  color: var(--text-secondary);
  background: rgba(255,255,255,0.05);
  border-radius: 16px;
  padding: 1rem;
  line-height: 1.7;
  margin-top: 0.75rem;
}

.agent-stream,
.rag-stream {
  display: grid;
  gap: 0.95rem;
}

.agent-step-box {
  display: grid;
  gap: 0.4rem;
  padding: 0.95rem 1rem;
  border-radius: 18px;
  background: rgba(255,255,255,0.06);
  border: 1px solid rgba(255,255,255,0.1);
}

.agent-step-box strong {
  color: #FFFFFF;
}

.agent-legend {
  display: flex;
  gap: 0.75rem;
  flex-wrap: wrap;
  margin-top: 1rem;
}

.agent-legend span {
  display: inline-flex;
  align-items: center;
  gap: 0.55rem;
  padding: 0.5rem 0.85rem;
  border-radius: 999px;
  font-size: 0.8rem;
  color: #FFFFFF;
  background: rgba(255,255,255,0.06);
}

.rank-row,
.confidence-row,
.bar-row {
  display: grid;
  grid-template-columns: 0.85fr 1.5fr 0.5fr;
  gap: 0.75rem;
  align-items: center;
}

.rank-label,
.confidence-label {
  color: var(--text-muted);
  font-size: 0.92rem;
}

.rank-bar,
.confidence-bar {
  height: 12px;
  border-radius: 999px;
  background: rgba(255,255,255,0.08);
  overflow: hidden;
}

.rank-fill,
.confidence-fill {
  height: 100%;
  border-radius: 999px;
  background: linear-gradient(90deg, #06B6D4, #2563EB);
}

.table-wrap {
  border-radius: 20px !important;
  overflow: hidden !important;
}

.alert-card {
  background: rgba(239, 68, 68, 0.16);
  border: 1px solid rgba(239, 68, 68, 0.25);
  border-radius: 22px;
  padding: 1.25rem 1.35rem;
  color: #FFFFFF;
}

.alert-text {
  margin: 0;
}

.footer-panel {
  margin-top: 1rem;
  padding: 1rem 1.25rem;
  border-radius: 22px;
  background: rgba(255,255,255,0.05);
  border: 1px solid rgba(255,255,255,0.1);
  color: var(--text-muted);
}

@media screen and (max-width: 1200px) {
  .hero-banner { grid-template-columns: 1fr; }
  .dashboard-shell { grid-template-columns: 1fr; }
}

@media screen and (max-width: 760px) {
  .hero-copy,
  .hero-status-card,
  .sidebar-panel-inner,
  .sidebar-card,
  .sidebar-network,
  .glass-panel {
    padding: 1.25rem;
  }
  .hero-stat-grid {
    grid-template-columns: 1fr;
  }
  .example-row {
    grid-template-columns: 1fr;
  }
}
"""
