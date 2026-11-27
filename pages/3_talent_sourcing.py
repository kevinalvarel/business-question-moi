import streamlit as st
import pandas as pd
from src.data_loader import load_candidates, load_job_openings
from src.matching_engine import rank_candidate_pool
from components.styles import inject_global_styles

inject_global_styles()

st.title("Talent Pool Sourcing & Custom Weights")
st.caption("Pencarian proaktif pada 1,300 basis data kandidat dengan bobot evaluasi yang dapat dikustomisasi.")

try:
    candidates_df = load_candidates()
    jobs_df = load_job_openings()
except Exception as e:
    st.error(f"Gagal memuat dataset: {e}")
    st.stop()

col_target_job, col_filter_pool = st.columns([1, 1])

with col_target_job:
    job_labels = {
        f"{r['job_id']} - {r['job_title']} ({r['company_name']}, {r['location_city']})": r["job_id"]
        for _, r in jobs_df.iterrows()
    }
    selected_label = st.selectbox("Pilih Posisi Target", options=list(job_labels.keys()), index=0)
    target_job_id = job_labels[selected_label]
    target_job_row = jobs_df[jobs_df["job_id"] == target_job_id].iloc[0]

with col_filter_pool:
    match_only_position = st.checkbox("Batasi hanya pelamar posisi serupa", value=True)
    min_exp_filter = st.slider("Filter Minimal Pengalaman (Tahun)", min_value=0, max_value=8, value=0)

with st.expander("Kustomisasi Bobot Penilaian Kualifikasi", expanded=False):
    st.caption("Sesuaikan proporsi pembobotan 5 dimensi kualifikasi sesuai prioritas posisi.")
    bw1, bw2, bw3, bw4, bw5 = st.columns(5)
    w_skill = bw1.slider("Skill Overlap", min_value=0.1, max_value=0.8, value=0.50, step=0.05)
    w_edu = bw2.slider("Pendidikan", min_value=0.0, max_value=0.4, value=0.15, step=0.05)
    w_exp = bw3.slider("Pengalaman", min_value=0.0, max_value=0.4, value=0.15, step=0.05)
    w_sal = bw4.slider("Kesesuaian Gaji", min_value=0.0, max_value=0.3, value=0.10, step=0.05)
    w_loc = bw5.slider("Lokasi/Relokasi", min_value=0.0, max_value=0.3, value=0.10, step=0.05)
    
    total_w = w_skill + w_edu + w_exp + w_sal + w_loc
    custom_weights = {
        "skill": w_skill / total_w,
        "edu": w_edu / total_w,
        "exp": w_exp / total_w,
        "sal": w_sal / total_w,
        "loc": w_loc / total_w,
    }
    st.info(f"Normalisasi Bobot Aktif: Skill ({custom_weights['skill']:.0%}), Edu ({custom_weights['edu']:.0%}), Exp ({custom_weights['exp']:.0%}), Gaji ({custom_weights['sal']:.0%}), Lokasi ({custom_weights['loc']:.0%})")

filtered_candidates = candidates_df.copy()
if min_exp_filter > 0:
    filtered_candidates = filtered_candidates[filtered_candidates["experience_years"] >= min_exp_filter]

ranked_df = rank_candidate_pool(
    target_job_row,
    filtered_candidates,
    weights=custom_weights,
    filter_position=match_only_position,
)

if ranked_df.empty:
    st.warning("Tidak ada kandidat yang memenuhi filter.")
    st.stop()

st.markdown('<div class="section-header">Hasil Peringkat Talent Pool</div>', unsafe_allow_html=True)

kpi1, kpi2, kpi3 = st.columns(3)
kpi1.metric("Kandidat Cocok Ditemukan", f"{len(ranked_df):,} Orang")
kpi2.metric("Skor Tertinggi (Rank #1)", f"{ranked_df['skor'].max():.1f}%")
kpi3.metric("Kandidat Qualified (≥ 85%)", f"{(ranked_df['skor'] >= 85.0).sum():,} Orang")

output_cols = ["rank", "nama", "candidate_id", "kota", "pendidikan", "pengalaman", "gaji_harapan", "skor", "tier"]
display_table = ranked_df[output_cols].copy()
display_table["gaji_harapan"] = display_table["gaji_harapan"].apply(lambda v: f"Rp {v:,.0f}" if pd.notna(v) else "-")
display_table.columns = ["Rank", "Nama", "ID", "Kota", "Pendidikan", "Exp (Thn)", "Gaji Harapan", "Skor (%)", "Status Triage"]

st.dataframe(display_table.head(25), use_container_width=True, hide_index=True)

csv_data = display_table.to_csv(index=False).encode("utf-8")
st.download_button(
    label="Download Shortlist Kandidat (CSV)",
    data=csv_data,
    file_name=f"shortlist_{target_job_row.get('company_name')}_{target_job_row.get('job_title')}.csv",
    mime="text/csv",
)

