import plotly.graph_objects as go
import streamlit as st

from utils.data_loader import get_player_gamelog, get_player_list


def render():
    st.title("⚔️ Head-to-Head Comparison")

    col1, col2 = st.columns(2)
    with col1:
        player_a = st.selectbox("Player A", get_player_list(), key="player_a")
    with col2:
        player_b = st.selectbox("Player B", get_player_list(), index=1, key="player_b")

    stat = st.selectbox("Compare by", ["PTS", "REB", "AST", "STL", "BLK"])
    n_games = st.slider("Last N games", 5, 82, 20)

    if player_a == player_b:
        st.warning("Select two different players.")
        return

    with st.spinner("Loading..."):
        df_a = get_player_gamelog(player_a).head(n_games)
        df_b = get_player_gamelog(player_b).head(n_games)

    avg_a = df_a[stat].mean()
    avg_b = df_b[stat].mean()

    c1, c2 = st.columns(2)
    c1.metric(f"{player_a} avg {stat}", f"{avg_a:.1f}")
    c2.metric(f"{player_b} avg {stat}", f"{avg_b:.1f}", f"{avg_b - avg_a:+.1f}")

    fig = go.Figure()
    fig.add_trace(
        go.Scatter(x=df_a["GAME_DATE"], y=df_a[stat], name=player_a, mode="lines+markers")
    )
    fig.add_trace(
        go.Scatter(x=df_b["GAME_DATE"], y=df_b[stat], name=player_b, mode="lines+markers")
    )
    fig.update_layout(
        title=f"{stat} — {player_a} vs {player_b}",
        xaxis_title="Date",
        yaxis_title=stat,
    )
    st.plotly_chart(fig, use_container_width=True)
