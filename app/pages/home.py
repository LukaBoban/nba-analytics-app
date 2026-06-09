import streamlit as st


def render():
    st.title("🏀 NBA Analytics Dashboard")
    st.markdown(
        "Player performance analysis and game predictions powered by XGBoost and real NBA data."
    )

    st.markdown("---")

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Seasons of Data", "3", "2022–2025")
    with col2:
        st.metric("Active Players", "~500", "Updated nightly")
    with col3:
        st.metric("Model MAE", "~4.8 pts", "Points prediction")

    st.markdown("---")
    st.markdown("### Get Started")
    st.markdown(
        "- **Player Performance** — Explore stat trends, rolling averages, and hot/cold streaks\n"
        "- **Game Predictions** — See ML-powered next-game stat line forecasts\n"
        "- **Head-to-Head** — Compare two players side by side"
    )
