from pathlib import Path
import pandas as pd
import streamlit as st

def _resolve_data_dir() -> Path:
    candidates = [
        Path(__file__).resolve().parent.parent / "data" / "processed",
        Path("data/processed"),
        Path("../data/processed"),
    ]
    for p in candidates:
        if p.exists() and p.is_dir():
            return p
    raise FileNotFoundError("Processed data directory not found.")

@st.cache_data
def load_candidates() -> pd.DataFrame:
    data_dir = _resolve_data_dir()
    return pd.read_csv(data_dir / "candidates_clean.csv")

@st.cache_data
def load_job_openings() -> pd.DataFrame:
    data_dir = _resolve_data_dir()
    return pd.read_csv(data_dir / "job_openings_clean.csv")

@st.cache_data
def load_applications() -> pd.DataFrame:
    data_dir = _resolve_data_dir()
    return pd.read_csv(data_dir / "applications_clean.csv")

@st.cache_data
def load_matching_top3() -> pd.DataFrame:
    data_dir = _resolve_data_dir()
    return pd.read_csv(data_dir / "candidate_job_matching_top3.csv")

