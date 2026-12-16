from pathlib import Path
import streamlit as st
from components.styles import inject_global_styles

LOGO_PATH = Path(__file__).resolve().parent / "src" / "public" / "icons" / "moi-fresh.png"

st.set_page_config(
    page_title="MOI Brands HR Dashboard",
    page_icon=str(LOGO_PATH),
    layout="wide",
    initial_sidebar_state="expanded",
)

inject_global_styles()
st.logo(str(LOGO_PATH), icon_image=str(LOGO_PATH), size="large")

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

teams_page = st.Page(
    "pages/4_teams.py",
    title="Teams",
    icon="👥",
)

nav = st.navigation({
    "Operasional Rekrutmen": [dashboard_page, sourcing_page],
    "Diagnostik & Wawasan": [analytics_page],
    "Tentang": [teams_page],
})

with st.sidebar:
    st.markdown("<div class='side-title'>MOI Brands HR Portal</div>", unsafe_allow_html=True)
    st.caption("Salad MOI • EatFit • Hola Jus • Kopi Buah")
    st.markdown("---")
    st.caption("Mode tampilan: buka menu ⋮ di kanan atas, pilih Settings, lalu pilih tema Light, Dark, atau ikuti sistem.")

nav.run()

