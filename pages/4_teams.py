import streamlit as st
from components.styles import inject_global_styles

inject_global_styles()

st.title("Teams")
st.caption("Tim pengembang sistem HR MOI Brands | Candidate Matching & Recruitment Acceleration.")

TEAM_MEMBERS = [
    {
        "id": "DS716B6Y1196",
        "name": "Muhammad Kevin Alvarel",
        "role": "Data Science Specialist",
    },
    {
        "id": "DS748B6X1943",
        "name": "Nabila Carrissa Dewi",
        "role": "Data Science Specialist",
    },
    {
        "id": "FS331B6Y0632",
        "name": "Firzatullah Tri Ardana",
        "role": "AI Full-Stack Developer",
    },
    {
        "id": "FS716B6Y1264",
        "name": "Muhammad Sahrul Ramadhan",
        "role": "AI Full-Stack Developer",
    },
    {
        "id": "AE716B6Y1265",
        "name": "Muhammad Sausan Syafiq",
        "role": "AI Engineer",
    },
    {
        "id": "AE265B6Y1203",
        "name": "Muhammad Mufid Ihsan",
        "role": "AI Engineer",
    },
]

cols = st.columns(2)
for idx, member in enumerate(TEAM_MEMBERS):
    with cols[idx % 2]:
        st.markdown(
            f"""<div class="team-card">
                <span class="team-id">{member['id']}</span>
                <div class="team-name">{member['name']}</div>
                <div class="team-role">{member['role']}</div>
            </div>""",
            unsafe_allow_html=True,
        )

