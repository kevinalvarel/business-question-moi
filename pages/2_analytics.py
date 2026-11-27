import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from src.data_loader import load_applications, load_job_openings
from components.styles import inject_global_styles

inject_global_styles()

st.title("Recruitment Analytics & Funnel Diagnostics")
st.caption("Analisis bottleneck proses seleksi, durasi rekrutmen, dan simulasi dampak efisiensi waktu.")

try:
    app_df = load_applications()
    jobs_df = load_job_openings()
except Exception as e:
    st.error(f"Gagal memuat dataset: {e}")
    st.stop()

col_funnel, col_bottleneck = st.columns([1, 1])

with col_funnel:
    st.markdown('<div class="section-header">Recruitment Funnel</div>', unsafe_allow_html=True)
    funnel_stages = ["CV Screening", "HR Interview", "Assessment", "User Interview", "Offering", "Hired"]
    stage_counts = app_df["stage_reached"].value_counts()
    
    funnel_data = pd.DataFrame({
        "Stage": funnel_stages,
        "Candidates": [stage_counts.get(s, 0) for s in funnel_stages],
    })
    funnel_data["Percentage"] = (funnel_data["Candidates"] / len(app_df)) * 100
    
    fig_funnel = px.bar(
        funnel_data,
        x="Candidates",
        y="Stage",
        orientation="h",
        text=funnel_data.apply(lambda r: f"{r['Candidates']:,} ({r['Percentage']:.1f}%)", axis=1),
        color="Stage",
        color_discrete_sequence=["#ef4444", "#f97316", "#facc15", "#38bdf8", "#818cf8", "#22c55e"],
    )
    fig_funnel.update_layout(
        paper_bgcolor="#000000",
        plot_bgcolor="#0b0f17",
        font=dict(color="#ffffff"),
        showlegend=False,
        yaxis=dict(autorange="reversed", gridcolor="#1f2937"),
        xaxis=dict(gridcolor="#1f2937"),
        margin=dict(l=20, r=20, t=10, b=20),
        height=320,
    )
    st.plotly_chart(fig_funnel, use_container_width=True)
    st.caption("53.3% pelamar (872 orang) langsung gugur di tahap skrining berkas awal.")

with col_bottleneck:
    st.markdown('<div class="section-header">Penyebab Gugur di CV Screening</div>', unsafe_allow_html=True)
    cv_rejections = app_df[app_df["stage_reached"] == "CV Screening"]["rejection_reason"].value_counts().head(6)
    
    fig_reasons = px.pie(
        values=cv_rejections.values,
        names=cv_rejections.index,
        hole=0.45,
        color_discrete_sequence=["#dc2626", "#ea580c", "#d97706", "#2563eb", "#7c3aed", "#64748b"],
    )
    fig_reasons.update_layout(
        paper_bgcolor="#000000",
        font=dict(color="#ffffff"),
        legend=dict(orientation="h", yanchor="bottom", y=-0.3, font=dict(size=10)),
        margin=dict(l=10, r=10, t=10, b=10),
        height=320,
    )
    st.plotly_chart(fig_reasons, use_container_width=True)
    st.caption("Lebih dari 90% diskualifikasi disebabkan kualifikasi dasar (skill, pendidikan, domisili).")

st.markdown('<div class="section-header">Analisis Durasi Rekrutmen (Recruitment Velocity)</div>', unsafe_allow_html=True)

app_with_jobs = app_df.merge(jobs_df[["job_id", "company_name", "department"]], on="job_id", how="left")
valid_hires = app_with_jobs[(app_with_jobs["date_flag"] == "OK") & (app_with_jobs["days_to_hire"] > 0)]

col_dur1, col_dur2 = st.columns(2)

with col_dur1:
    brand_hire_stats = valid_hires.groupby("company_name")["days_to_hire"].mean().reset_index()
    fig_brand_hire = px.bar(
        brand_hire_stats,
        x="company_name",
        y="days_to_hire",
        text=brand_hire_stats["days_to_hire"].apply(lambda v: f"{v:.1f} hari"),
        color="company_name",
        color_discrete_map={
            "Salad MOI": "#22c55e",
            "EatFit": "#f97316",
            "Hola Jus": "#06b6d4",
            "Kopi Buah": "#92400e",
        },
        title="Rata-rata Days-to-Hire per Brand",
    )
    fig_brand_hire.update_layout(
        paper_bgcolor="#000000",
        plot_bgcolor="#0b0f17",
        font=dict(color="#ffffff"),
        showlegend=False,
        xaxis=dict(title="", gridcolor="#1f2937"),
        yaxis=dict(title="Hari", gridcolor="#1f2937"),
        margin=dict(l=20, r=20, t=40, b=20),
        height=280,
    )
    st.plotly_chart(fig_brand_hire, use_container_width=True)

with col_dur2:
    dept_hire_stats = valid_hires.groupby("department")["days_to_hire"].mean().sort_values(ascending=False).reset_index()
    fig_dept_hire = px.bar(
        dept_hire_stats,
        x="days_to_hire",
        y="department",
        orientation="h",
        text=dept_hire_stats["days_to_hire"].apply(lambda v: f"{v:.1f} hari"),
        color_discrete_sequence=["#3b82f6"],
        title="Rata-rata Days-to-Hire per Departemen",
    )
    fig_dept_hire.update_layout(
        paper_bgcolor="#000000",
        plot_bgcolor="#0b0f17",
        font=dict(color="#ffffff"),
        showlegend=False,
        yaxis=dict(title="", autorange="reversed", gridcolor="#1f2937"),
        xaxis=dict(title="Hari", gridcolor="#1f2937"),
        margin=dict(l=20, r=20, t=40, b=20),
        height=280,
    )
    st.plotly_chart(fig_dept_hire, use_container_width=True)

st.markdown('<div class="section-header">Simulasi Dampak Efisiensi & Akselerasi Rekrutmen (ROI)</div>', unsafe_allow_html=True)
st.caption("Kalkulasikan penghematan jam kerja recruiter dan percepatan pengisian posisi jika skrining otomatis diimplementasikan.")

col_sim_in1, col_sim_in2 = st.columns(2)
with col_sim_in1:
    sim_applicants = st.slider("Jumlah Pelamar Tahunan", min_value=500, max_value=5000, value=len(app_df), step=100)
with col_sim_in2:
    sim_minutes_per_cv = st.slider("Menit Review Manual per CV", min_value=5, max_value=30, value=15, step=1)

manual_hours = (sim_applicants * sim_minutes_per_cv) / 60.0
automated_hours = ((sim_applicants * 0.18 * 3.0) + (sim_applicants * 0.17 * 10.0)) / 60.0
hours_saved = manual_hours - automated_hours
days_to_hire_saved = 13.5

c_res1, c_res2, c_res3 = st.columns(3)
c_res1.metric("Jam Skrining Manual", f"{manual_hours:.0f} Jam")
c_res2.metric("Jam Kerja Dihemat", f"{hours_saved:.0f} Jam", delta=f"{hours_saved/manual_hours*100:.1f}% efisiensi")
c_res3.metric("Percepatan Time-to-Hire", f"{days_to_hire_saved:.1f} Hari Lebih Cepat", delta="-30% durasi")

