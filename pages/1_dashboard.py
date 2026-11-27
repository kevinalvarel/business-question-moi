import streamlit as st
import pandas as pd
from src.data_loader import load_candidates, load_job_openings, load_matching_top3
from src.matching_engine import calculate_candidate_match, rank_candidate_pool
from components.styles import inject_global_styles
from components.kpi_cards import render_kpi_metrics
from components.candidate_inspector import render_candidate_inspector

inject_global_styles()

st.title("Candidate Matching & Ranking")
st.caption("Identifikasi kandidat paling sesuai berdasarkan 5 dimensi kualifikasi untuk mempercepat seleksi HR.")

try:
    candidates_df = load_candidates()
    jobs_df = load_job_openings()
    top3_df = load_matching_top3()
except Exception as e:
    st.error(f"Gagal memuat dataset: {e}")
    st.stop()

col_f1, col_f2 = st.columns(2)

brand_list = ["Semua Brand"] + sorted(jobs_df["company_name"].dropna().unique().tolist())
with col_f1:
    selected_brand = st.selectbox("Pilih Brand", options=brand_list, index=0)

filtered_jobs = jobs_df.copy()
if selected_brand != "Semua Brand":
    filtered_jobs = filtered_jobs[filtered_jobs["company_name"] == selected_brand]

job_options = {
    f"{r['job_id']} - {r['job_title']} ({r['company_name']}, {r['location_city']})": r["job_id"]
    for _, r in filtered_jobs.iterrows()
}

with col_f2:
    selected_job_label = st.selectbox(
        "Pilih Lowongan Pekerjaan",
        options=list(job_options.keys()),
        index=0 if job_options else None,
    )

if not selected_job_label:
    st.info("Tidak ada lowongan untuk brand ini.")
    st.stop()

selected_job_id = job_options[selected_job_label]
selected_job_row = jobs_df[jobs_df["job_id"] == selected_job_id].iloc[0]

with st.expander("Detail Kualifikasi Lowongan", expanded=False):
    c1, c2, c3, c4 = st.columns(4)
    c1.markdown(f"**Departemen:** {selected_job_row.get('department')}")
    c2.markdown(f"**Pendidikan Min:** {selected_job_row.get('min_education')}")
    c3.markdown(f"**Pengalaman Min:** {selected_job_row.get('min_experience_years')} tahun")
    c4.markdown(f"**Gaji Maksimal:** Rp {selected_job_row.get('salary_max', 0):,.0f}")
    st.markdown(f"**Required Skills:** {selected_job_row.get('required_skills')}")

ranked_candidates = rank_candidate_pool(
    selected_job_row,
    candidates_df,
    filter_position=True,
)

if ranked_candidates.empty:
    st.warning("Tidak ditemukan kandidat dengan minat posisi yang sesuai di database.")
    st.stop()

total_count = len(ranked_candidates)
qualified_count = int((ranked_candidates["skor"] >= 85.0).sum())
under_review_count = int(((ranked_candidates["skor"] >= 70.0) & (ranked_candidates["skor"] < 85.0)).sum())
not_qualified_count = int((ranked_candidates["skor"] < 70.0).sum())

render_kpi_metrics(total_count, qualified_count, under_review_count, not_qualified_count, layout="2x2")

st.markdown('<div class="section-header">Candidate Ranking List</div>', unsafe_allow_html=True)

tier_filter = st.radio(
    "Filter Status Kualifikasi",
    options=["Semua Status", "Qualified (≥ 85%)", "Under Review (70% - 84.9%)", "Not Qualified (< 70%)"],
    horizontal=True,
    index=0,
)

display_df = ranked_candidates.copy()
if tier_filter == "Qualified (≥ 85%)":
    display_df = display_df[display_df["skor"] >= 85.0]
elif tier_filter == "Under Review (70% - 84.9%)":
    display_df = display_df[(display_df["skor"] >= 70.0) & (display_df["skor"] < 85.0)]
elif tier_filter == "Not Qualified (< 70%)":
    display_df = display_df[display_df["skor"] < 70.0]

if display_df.empty:
    st.info("Tidak ada kandidat untuk filter status yang dipilih.")
else:
    candidate_choices = {
        f"Rank #{r['rank']} | {r['nama']} ({r['candidate_id']}) - Match: {r['skor']:.1f}% [{r['tier']}]": r["candidate_id"]
        for _, r in display_df.iterrows()
    }
    
    selected_candidate_label = st.selectbox(
        "Pilih Kandidat untuk Inspeksi Profil & Skill Gap",
        options=list(candidate_choices.keys()),
        index=0,
    )
    
    selected_cand_id = candidate_choices[selected_candidate_label]
    cand_row = candidates_df[candidates_df["candidate_id"] == selected_cand_id].iloc[0]
    match_res = calculate_candidate_match(cand_row, selected_job_row)
    
    render_candidate_inspector(cand_row, selected_job_row, match_res)

    with st.expander("Tabel Lengkap Peringkat Pelamar", expanded=False):
        table_cols = ["rank", "nama", "candidate_id", "kota", "pendidikan", "pengalaman", "skor", "tier"]
        clean_table = display_df[table_cols].copy()
        clean_table.columns = ["Rank", "Nama", "ID", "Kota", "Pendidikan", "Exp (Thn)", "Skor (%)", "Status"]
        st.dataframe(clean_table, use_container_width=True, hide_index=True)

