import streamlit as st
from components.styles import inject_global_styles

st.set_page_config(
    page_title="HR MOI Brands | Candidate Matching & Recruitment Acceleration",
    page_icon="🥗",
    layout="wide",
    initial_sidebar_state="expanded",
)

inject_global_styles()

dashboard_page = st.Page(
    "pages/1_dashboard.py",
    title="Matching & Ranking",
    icon="🎯",
    default=True,
)

analytics_page = st.Page(
    "pages/2_analytics.py",
    title="Recruitment Analytics",
    icon="📊",
)

sourcing_page = st.Page(
    "pages/3_talent_sourcing.py",
    title="Talent Sourcing",
    icon="🔍",
)

nav = st.navigation({
    "Operasional Rekrutmen": [dashboard_page, sourcing_page],
    "Diagnostik & Wawasan": [analytics_page],
})

with st.sidebar:
    st.markdown("<div style='font-size: 1.1rem; font-weight: 700; color: #22c55e;'>MOI Brands HR Portal</div>", unsafe_allow_html=True)
    st.caption("Salad MOI • EatFit • Hola Jus • Kopi Buah")
    st.markdown("---")

nav.run()

