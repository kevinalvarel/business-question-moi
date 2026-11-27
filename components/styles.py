import streamlit as st

def inject_global_styles() -> None:
    st.markdown(
        """<style>
        .stApp {
            background-color: #000000;
            color: #ffffff;
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
        }

        .metric-card {
            background-color: #0b0f17;
            border: 1px solid #1f2937;
            border-radius: 8px;
            padding: 1rem 1.25rem;
            margin-bottom: 0.75rem;
        }

        .metric-label {
            font-size: 0.875rem;
            color: #9ca3af;
            font-weight: 500;
            margin-bottom: 0.25rem;
        }

        .metric-value-white {
            font-size: 2rem;
            font-weight: 700;
            color: #ffffff;
            line-height: 1.1;
        }

        .metric-value-green {
            font-size: 2rem;
            font-weight: 700;
            color: #22c55e;
            line-height: 1.1;
        }

        .metric-value-amber {
            font-size: 2rem;
            font-weight: 700;
            color: #eab308;
            line-height: 1.1;
        }

        .metric-value-red {
            font-size: 2rem;
            font-weight: 700;
            color: #ef4444;
            line-height: 1.1;
        }

        .badge-qualified {
            background-color: rgba(34, 197, 94, 0.15);
            color: #22c55e;
            border: 1px solid rgba(34, 197, 94, 0.3);
            border-radius: 4px;
            padding: 0.2rem 0.5rem;
            font-size: 0.75rem;
            font-weight: 600;
        }

        .badge-under-review {
            background-color: rgba(234, 179, 8, 0.15);
            color: #eab308;
            border: 1px solid rgba(234, 179, 8, 0.3);
            border-radius: 4px;
            padding: 0.2rem 0.5rem;
            font-size: 0.75rem;
            font-weight: 600;
        }

        .badge-not-qualified {
            background-color: rgba(239, 68, 68, 0.15);
            color: #ef4444;
            border: 1px solid rgba(239, 68, 68, 0.3);
            border-radius: 4px;
            padding: 0.2rem 0.5rem;
            font-size: 0.75rem;
            font-weight: 600;
        }

        .skill-tag-matched {
            display: inline-block;
            background-color: #064e3b;
            color: #6ee7b7;
            padding: 0.2rem 0.55rem;
            border-radius: 4px;
            font-size: 0.8rem;
            margin: 0.15rem;
        }

        .skill-tag-missing {
            display: inline-block;
            background-color: #7f1d1d;
            color: #fca5a5;
            padding: 0.2rem 0.55rem;
            border-radius: 4px;
            font-size: 0.8rem;
            margin: 0.15rem;
        }

        .skill-tag-extra {
            display: inline-block;
            background-color: #1e293b;
            color: #cbd5e1;
            padding: 0.2rem 0.55rem;
            border-radius: 4px;
            font-size: 0.8rem;
            margin: 0.15rem;
        }

        .section-header {
            font-size: 1.25rem;
            font-weight: 700;
            color: #ffffff;
            margin-top: 1.25rem;
            margin-bottom: 0.75rem;
        }

        div[data-baseweb="select"] > div {
            background-color: #111827 !important;
            border-color: #374151 !important;
            color: #ffffff !important;
        }
        </style>""",
        unsafe_allow_html=True,
    )

