"""
data_loader.py
--------------
Shared utility functions for loading NBA data in the Streamlit app.
Uses st.cache_data to avoid re-fetching on every interaction.
"""

import time

import pandas as pd
import streamlit as st
from nba_api.stats.endpoints import playergamelog
from nba_api.stats.static import players


@st.cache_data(ttl=3600)
def get_player_list() -> list:
    """Returns a sorted list of active player names."""
    active = players.get_active_players()
    return sorted([p["full_name"] for p in active])


@st.cache_data(ttl=3600)
def get_player_gamelog(player_name: str, season: str = "2024-25") -> pd.DataFrame:
    """Fetches and returns a player's game log for the given season."""
    matches = players.find_players_by_full_name(player_name)
    if not matches:
        return pd.DataFrame()

    player_id = matches[0]["id"]
    time.sleep(0.6)  # Rate limit courtesy

    log = playergamelog.PlayerGameLog(player_id=player_id, season=season)
    df = log.get_data_frames()[0]
    df["GAME_DATE"] = pd.to_datetime(df["GAME_DATE"])
    return df.sort_values("GAME_DATE", ascending=False).reset_index(drop=True)


def build_prediction_features(df: pd.DataFrame, is_home: bool, rest_days: int) -> dict:
    """Builds a feature dict for the prediction model from recent game log data."""
    if df.empty:
        return {}

    return {
        "pts_avg_3":       df["PTS"].head(3).mean(),
        "pts_avg_5":       df["PTS"].head(5).mean(),
        "pts_avg_10":      df["PTS"].head(10).mean(),
        "reb_avg_5":       df["REB"].head(5).mean(),
        "ast_avg_5":       df["AST"].head(5).mean(),
        "fg_pct_avg_5":    df["FG_PCT"].head(5).mean(),
        "min_avg_5":       df["MIN"].head(5).mean(),
        "is_home":         int(is_home),
        "rest_days":       rest_days,
        "is_back_to_back": int(rest_days <= 1),
        "pts_season_avg":  df["PTS"].mean(),
    }
