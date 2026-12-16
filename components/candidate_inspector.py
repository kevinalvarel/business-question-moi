from typing import Any, Dict
import plotly.graph_objects as go
import streamlit as st
import pandas as pd
from components.theme import ACCENT, GRID, RADAR_FILL, plotly_layout


def render_candidate_inspector(
    candidate: pd.Series,
    job: pd.Series,
    match_result: Dict[str, Any],
) -> None:
    score = match_result["score"]
    tier = match_result["tier"]
    badge_cls = {
        "Qualified": "badge-qualified",
        "Under Review": "badge-under-review",
        "Not Qualified": "badge-not-qualified",
    }.get(tier, "badge-under-review")
    score_cls = {
        "Qualified": "tier-qualified",
        "Under Review": "tier-review",
        "Not Qualified": "tier-not",
    }.get(tier, "tier-review")

    st.markdown(
        f"""<div class="inspector-card">
            <div class="inspector-head">
                <div>
                    <h3 class="inspector-name">{candidate.get('full_name')}</h3>
                    <span class="inspector-meta">ID: {candidate.get('candidate_id')} • Domisili: {candidate.get('city')}</span>
                </div>
                <div style="text-align: right;">
                    <span class="{badge_cls}">{tier}</span>
                    <div class="inspector-score {score_cls}">{score:.1f}%</div>
                </div>
            </div>
        </div>""",
        unsafe_allow_html=True,
    )

    col_chart, col_skills = st.columns([1, 1])

    with col_chart:
        sub = match_result["sub_scores"]
        categories = ["Skills", "Pendidikan", "Pengalaman", "Gaji", "Lokasi"]
        values = [sub["skill"], sub["edu"], sub["exp"], sub["sal"], sub["loc"]]

        fig = go.Figure()
        fig.add_trace(go.Scatterpolar(
            r=values + [values[0]],
            theta=categories + [categories[0]],
            fill="toself",
            fillcolor=RADAR_FILL,
            line=dict(color=ACCENT, width=2),
            name="Kesesuaian",
        ))
        fig.update_layout(**plotly_layout(
            polar=dict(
                radialaxis=dict(visible=True, range=[0, 100], gridcolor=GRID, linecolor=GRID),
                angularaxis=dict(gridcolor=GRID, linecolor=GRID),
                bgcolor="rgba(0,0,0,0)",
            ),
            margin=dict(l=35, r=35, t=25, b=25),
            height=280,
            showlegend=False,
        ))
        st.plotly_chart(fig, use_container_width=True)

    with col_skills:
        details = match_result["skills_detail"]
        st.markdown("<div class='skill-title'>Skill Gap Analysis</div>", unsafe_allow_html=True)

        matched = details["matched"]
        missing = details["missing"]
        extra = details["extra"]

        if matched:
            matched_html = " ".join([f"<span class='skill-tag-matched'>✓ {s}</span>" for s in matched])
            st.markdown(f"<div style='margin-bottom: 0.5rem;'><span class='skill-label'>Matched ({len(matched)}):</span><br>{matched_html}</div>", unsafe_allow_html=True)

        if missing:
            missing_html = " ".join([f"<span class='skill-tag-missing'>✗ {s}</span>" for s in missing])
            st.markdown(f"<div style='margin-bottom: 0.5rem;'><span class='skill-label'>Missing ({len(missing)}):</span><br>{missing_html}</div>", unsafe_allow_html=True)
        else:
            st.markdown("<span class='skill-tag-matched'>✓ Seluruh skill wajib lowongan terpenuhi</span>", unsafe_allow_html=True)

        if extra:
            extra_html = " ".join([f"<span class='skill-tag-extra'>+ {s}</span>" for s in extra[:6]])
            st.markdown(f"<div><span class='skill-label'>Bonus ({len(extra)}):</span><br>{extra_html}</div>", unsafe_allow_html=True)

    btn_col1, btn_col2, btn_col3 = st.columns(3)
    with btn_col1:
        if st.button("Fast-Track Interview", key=f"btn_interview_{candidate.get('candidate_id')}", use_container_width=True):
            st.success(f"Jadwal interview untuk {candidate.get('full_name')} dikirim ke antrean recruiter.")
    with btn_col2:
        if st.button("Simpan Talent Pool", key=f"btn_pool_{candidate.get('candidate_id')}", use_container_width=True):
            st.info(f"{candidate.get('full_name')} ditandai untuk rekrutmen gelombang berikutnya.")
    with btn_col3:
        if st.button("Beri Feedback", key=f"btn_feedback_{candidate.get('candidate_id')}", use_container_width=True):
            st.caption(f"Template feedback otomatis disiapkan berdasarkan skill gap ({len(missing)} skill belum sesuai).")
