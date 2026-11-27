import streamlit as st

def render_kpi_metrics(
    total: int,
    qualified: int,
    under_review: int,
    not_qualified: int,
    layout: str = "2x2",
) -> None:
    if layout == "2x2":
        col_left, col_right = st.columns(2)
        with col_left:
            st.markdown(
                f"""<div class="metric-card">
                    <div class="metric-label">Total Candidates</div>
                    <div class="metric-value-white">{total:,}</div>
                </div>
                <div class="metric-card">
                    <div class="metric-label">Under Review (70% - 84.9%)</div>
                    <div class="metric-value-amber">{under_review:,}</div>
                </div>""",
                unsafe_allow_html=True,
            )
        with col_right:
            st.markdown(
                f"""<div class="metric-card">
                    <div class="metric-label">Qualified (≥ 85%)</div>
                    <div class="metric-value-green">{qualified:,}</div>
                </div>
                <div class="metric-card">
                    <div class="metric-label">Not Qualified (< 70%)</div>
                    <div class="metric-value-white">{not_qualified:,}</div>
                </div>""",
                unsafe_allow_html=True,
            )
    else:
        c1, c2, c3, c4 = st.columns(4)
        c1.markdown(
            f"""<div class="metric-card">
                <div class="metric-label">Total Candidates</div>
                <div class="metric-value-white">{total:,}</div>
            </div>""",
            unsafe_allow_html=True,
        )
        c2.markdown(
            f"""<div class="metric-card">
                <div class="metric-label">Qualified (≥ 85%)</div>
                <div class="metric-value-green">{qualified:,}</div>
            </div>""",
            unsafe_allow_html=True,
        )
        c3.markdown(
            f"""<div class="metric-card">
                <div class="metric-label">Under Review</div>
                <div class="metric-value-amber">{under_review:,}</div>
            </div>""",
            unsafe_allow_html=True,
        )
        c4.markdown(
            f"""<div class="metric-card">
                <div class="metric-label">Not Qualified</div>
                <div class="metric-value-white">{not_qualified:,}</div>
            </div>""",
            unsafe_allow_html=True,
        )

