"""
app.py
------
Main entry point for the NBA Analytics Streamlit app.

Usage:
    streamlit run app/app.py
"""

import streamlit as st

st.set_page_config(
    page_title="NBA Analytics",
    page_icon="🏀",
    layout="wide",
    initial_sidebar_state="expanded",
)
hide_streamlit_nav = """
    <style>
    [data-testid="stSidebarNav"] {display: none;}
    </style>
"""
st.markdown(hide_streamlit_nav, unsafe_allow_html=True)

# Sidebar navigation
st.sidebar.title("🏀 NBA Analytics")
st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Navigate",
    ["Home", "Player Performance", "Game Predictions", "Head-to-Head"],
)

st.sidebar.markdown("---")
st.sidebar.caption("Data via nba_api · Model: XGBoost")

# Route to pages
if page == "Home":
    from pages import home
    home.render()
elif page == "Player Performance":
    from pages import player_performance
    player_performance.render()
elif page == "Game Predictions":
    from pages import predictions
    predictions.render()
elif page == "Head-to-Head":
    from pages import head_to_head
    head_to_head.render()
