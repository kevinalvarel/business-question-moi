from typing import Any, Dict
import plotly.graph_objects as go
import streamlit as st
import pandas as pd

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
    
    st.markdown(
        f"""<div style="background-color: #0d1117; border: 1px solid #1f2937; border-radius: 8px; padding: 1.25rem; margin-top: 1rem;">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.75rem;">
                <div>
                    <h3 style="margin: 0; color: #ffffff; font-size: 1.2rem;">{candidate.get('full_name')}</h3>
                    <span style="color: #9ca3af; font-size: 0.85rem;">ID: {candidate.get('candidate_id')} • Domisili: {candidate.get('city')}</span>
                </div>
                <div style="text-align: right;">
                    <span class="{badge_cls}">{tier}</span>
                    <div style="font-size: 1.5rem; font-weight: 700; color: #22c55e; margin-top: 0.25rem;">{score:.1f}%</div>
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
            fillcolor="rgba(34, 197, 94, 0.25)",
            line=dict(color="#22c55e", width=2),
            name="Kesesuaian",
        ))
        fig.update_layout(
            polar=dict(
                radialaxis=dict(visible=True, range=[0, 100], color="#9ca3af", gridcolor="#1f2937"),
                angularaxis=dict(color="#e5e7eb", gridcolor="#1f2937"),
                bgcolor="#0b0f17",
            ),
            paper_bgcolor="#000000",
            margin=dict(l=35, r=35, t=25, b=25),
            height=280,
            showlegend=False,
        )
        st.plotly_chart(fig, use_container_width=True)
        
    with col_skills:
        details = match_result["skills_detail"]
        st.markdown("<div style='font-size: 0.9rem; font-weight: 600; color: #ffffff; margin-bottom: 0.4rem;'>Skill Gap Analysis</div>", unsafe_allow_html=True)
        
        matched = details["matched"]
        missing = details["missing"]
        extra = details["extra"]
        
        if matched:
            matched_html = " ".join([f"<span class='skill-tag-matched'>✓ {s}</span>" for s in matched])
            st.markdown(f"<div style='margin-bottom: 0.5rem;'><span style='font-size: 0.75rem; color: #9ca3af;'>Matched ({len(matched)}):</span><br>{matched_html}</div>", unsafe_allow_html=True)
            
        if missing:
            missing_html = " ".join([f"<span class='skill-tag-missing'>✗ {s}</span>" for s in missing])
            st.markdown(f"<div style='margin-bottom: 0.5rem;'><span style='font-size: 0.75rem; color: #9ca3af;'>Missing ({len(missing)}):</span><br>{missing_html}</div>", unsafe_allow_html=True)
        else:
            st.markdown("<div style='font-size: 0.8rem; color: #22c55e; margin-bottom: 0.5rem;'>✓ Seluruh skill wajib lowongan terpenuhi</div>", unsafe_allow_html=True)
            
        if extra:
            extra_html = " ".join([f"<span class='skill-tag-extra'>+ {s}</span>" for s in extra[:6]])
            st.markdown(f"<div><span style='font-size: 0.75rem; color: #9ca3af;'>Bonus ({len(extra)}):</span><br>{extra_html}</div>", unsafe_allow_html=True)
            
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

