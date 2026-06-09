import pandas as pd
import plotly.express as px
import streamlit as st

from utils.data_loader import get_player_list, get_player_gamelog


def render():
    st.title("📊 Player Performance")

    player_name = st.selectbox("Select a player", get_player_list())

    if not player_name:
        st.info("Select a player to get started.")
        return

    with st.spinner("Loading game log..."):
        df = get_player_gamelog(player_name)

    if df.empty:
        st.warning("No data found for this player.")
        return

    stat = st.selectbox("Stat to analyse", ["PTS", "REB", "AST", "STL", "BLK"])
    n_games = st.slider("Last N games", 10, 82, 20)

    df_recent = df.head(n_games).copy()
    df_recent[f"{stat}_rolling5"] = df_recent[stat].rolling(5, min_periods=1).mean()

    fig = px.line(
        df_recent,
        x="GAME_DATE",
        y=[stat, f"{stat}_rolling5"],
        labels={"value": stat, "GAME_DATE": "Date"},
        title=f"{player_name} — {stat} (last {n_games} games)",
    )
    st.plotly_chart(fig, use_container_width=True)

    # Hot/cold indicator
    season_avg = df[stat].mean()
    last5_avg = df.head(5)[stat].mean()
    delta = last5_avg - season_avg

    col1, col2, col3 = st.columns(3)
    col1.metric("Season avg", f"{season_avg:.1f}")
    col2.metric("Last 5 avg", f"{last5_avg:.1f}", f"{delta:+.1f}")
    col3.metric(
        "Form",
        "🔥 Hot" if delta > 2 else "❄️ Cold" if delta < -2 else "➡️ Neutral",
    )

    with st.expander("View raw game log"):
        st.dataframe(
            df_recent[["GAME_DATE", "MATCHUP", "WL", "MIN", "PTS", "REB", "AST", "FG_PCT"]]
        )
