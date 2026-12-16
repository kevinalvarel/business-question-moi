import streamlit as st

# Semua warna di sini turun dari tema bawaan Streamlit lewat `currentColor`
# (teks) atau berupa warna mid-tone yang lolos kontras di Light maupun Dark.
# Dengan begitu pergantian tema langsung terlihat tanpa rerun atau refresh.
_CSS = """
/* Logo sidebar */
[data-testid="stSidebar"] [data-testid="stSidebarHeader"] {
    height: auto !important;
    padding: 1.25rem 1rem 0.75rem 1rem !important;
    align-items: center !important;
}

[data-testid="stSidebar"] [data-testid="stLogo"],
[data-testid="stSidebar"] img[data-testid="stLogo"],
[data-testid="stSidebar"] [data-testid="stSidebarLogo"],
[data-testid="stSidebar"] img[data-testid="stSidebarLogo"],
[data-testid="stSidebarHeader"] img {
    height: 92px !important;
    max-height: 92px !important;
    width: auto !important;
    object-fit: contain !important;
}

.side-title { font-size: 1.1rem; font-weight: 700; }

/* Teks grafik Plotly mengikuti warna teks tema aktif */
[data-testid="stPlotlyChart"] .xtick text,
[data-testid="stPlotlyChart"] .ytick text,
[data-testid="stPlotlyChart"] .g-xtitle text,
[data-testid="stPlotlyChart"] .g-ytitle text,
[data-testid="stPlotlyChart"] .gtitle,
[data-testid="stPlotlyChart"] .legendtext,
[data-testid="stPlotlyChart"] .angularaxistick text,
[data-testid="stPlotlyChart"] .radialaxistick text,
[data-testid="stPlotlyChart"] .bartext-outside {
    fill: currentColor !important;
}

/* Kartu */
.metric-card, .team-card, .inspector-card {
    background-color: color-mix(in srgb, currentColor 5%, transparent);
    border: 1px solid color-mix(in srgb, currentColor 22%, transparent);
    border-radius: 10px;
}

.metric-card { padding: 1rem 1.25rem; margin-bottom: 0.75rem; }
.team-card { padding: 1.15rem 1.25rem; margin-bottom: 0.85rem; }
.inspector-card { padding: 1.25rem; margin-top: 1rem; }

.metric-label, .inspector-meta, .skill-label, .team-role {
    color: color-mix(in srgb, currentColor 75%, transparent);
}

.metric-label { font-size: 0.875rem; font-weight: 500; margin-bottom: 0.25rem; }
.metric-value-dark, .metric-value-white { font-size: 2rem; font-weight: 700; line-height: 1.15; }
.metric-value-green { font-size: 2rem; font-weight: 700; color: #0e9467; line-height: 1.15; }
.metric-value-amber { font-size: 2rem; font-weight: 700; color: #c4660b; line-height: 1.15; }
.metric-value-red { font-size: 2rem; font-weight: 700; color: #e5484d; line-height: 1.15; }

/* Chip status: latar solid + teks putih, kontras >= 5:1 di kedua tema */
.badge-qualified, .badge-under-review, .badge-not-qualified,
.skill-tag-matched, .skill-tag-missing, .skill-tag-extra, .team-id {
    display: inline-block;
    color: #ffffff;
    border-radius: 6px;
    font-weight: 600;
}

.badge-qualified, .badge-under-review, .badge-not-qualified { padding: 0.2rem 0.55rem; font-size: 0.75rem; }
.skill-tag-matched, .skill-tag-missing, .skill-tag-extra { padding: 0.2rem 0.55rem; font-size: 0.8rem; margin: 0.15rem; font-weight: 500; }

.badge-qualified, .skill-tag-matched { background-color: #067a52; }
.badge-under-review { background-color: #b45309; }
.badge-not-qualified, .skill-tag-missing { background-color: #9e303b; }
.skill-tag-extra { background-color: #475569; }

.section-header { font-size: 1.25rem; font-weight: 700; margin-top: 1.25rem; margin-bottom: 0.75rem; }

.inspector-head { display: flex; justify-content: space-between; align-items: center; gap: 1rem; flex-wrap: wrap; }
.inspector-name { margin: 0; font-size: 1.2rem; }
.inspector-meta { font-size: 0.85rem; }
.inspector-score { font-size: 1.5rem; font-weight: 700; margin-top: 0.25rem; }
.inspector-score.tier-qualified { color: #0e9467; }
.inspector-score.tier-review { color: #c4660b; }
.inspector-score.tier-not { color: #e5484d; }
.skill-title { font-size: 0.9rem; font-weight: 600; margin-bottom: 0.4rem; }
.skill-label { font-size: 0.75rem; }

.team-id {
    font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
    font-size: 0.78rem;
    background-color: #0068c9;
    padding: 0.15rem 0.5rem;
    margin-bottom: 0.45rem;
}
.team-name { font-size: 1.05rem; font-weight: 700; margin-bottom: 0.2rem; }
.team-role { font-size: 0.875rem; font-weight: 500; }

/* Interaksi */
a[href], button, summary, select, [role="button"], [role="tab"], label[for] { cursor: pointer; }

button:focus-visible, a:focus-visible, input:focus-visible,
select:focus-visible, [tabindex]:focus-visible {
    outline: 2px solid #3b82f6 !important;
    outline-offset: 2px !important;
}

@media (prefers-reduced-motion: reduce) {
    *, *::before, *::after { transition-duration: 0.01ms !important; animation-duration: 0.01ms !important; }
}
"""


def inject_global_styles() -> None:
    st.markdown(f"<style>{_CSS}</style>", unsafe_allow_html=True)
