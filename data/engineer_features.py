"""
engineer_features.py
--------------------
Transforms raw game logs into model-ready features.
Run after fetch_data.py.

Usage:
    python data/engineer_features.py
"""

import pandas as pd
import numpy as np

RAW_PATH = "data/raw/player_gamelogs.csv"
OUTPUT_PATH = "data/processed/features.csv"

ROLLING_WINDOWS = [3, 5, 10]
STAT_COLS = ["PTS", "REB", "AST", "STL", "BLK", "TOV", "FG_PCT", "FG3_PCT", "MIN"]


def engineer_features(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    # Parse dates and sort chronologically
    df["GAME_DATE"] = pd.to_datetime(df["GAME_DATE"])
    df = df.sort_values(["player_id", "GAME_DATE"])

    # Home/away flag
    df["is_home"] = df["MATCHUP"].str.contains("vs.").astype(int)

    # Win/loss as binary
    df["won"] = (df["WL"] == "W").astype(int)

    # Rest days since last game
    df["rest_days"] = (
        df.groupby("player_id")["GAME_DATE"]
        .diff()
        .dt.days
        .fillna(3)  # Assume 3 days rest for first game of season
    )
    df["is_back_to_back"] = (df["rest_days"] <= 1).astype(int)

    # Rolling averages per player (shift by 1 to avoid leakage)
    for col in STAT_COLS:
        if col in df.columns:
            for window in ROLLING_WINDOWS:
                df[f"{col.lower()}_avg_{window}"] = (
                    df.groupby("player_id")[col]
                    .transform(lambda x: x.shift(1).rolling(window, min_periods=1).mean())
                )

    # Season average up to that game (expanding mean, no leakage)
    for col in ["PTS", "REB", "AST"]:
        if col in df.columns:
            df[f"{col.lower()}_season_avg"] = (
                df.groupby(["player_id", "SEASON_ID"])[col]
                .transform(lambda x: x.shift(1).expanding().mean())
            )

    # Fantasy score (DraftKings scoring)
    df["fantasy_score"] = (
        df["PTS"] * 1.0
        + df["REB"] * 1.25
        + df["AST"] * 1.5
        + df["STL"] * 2.0
        + df["BLK"] * 2.0
        - df["TOV"] * 0.5
    )

    return df


if __name__ == "__main__":
    print("Engineering features...")
    raw = pd.read_csv(RAW_PATH)
    features = engineer_features(raw)
    features.to_csv(OUTPUT_PATH, index=False)
    print(f"Done! Saved {len(features):,} rows with {len(features.columns)} features to {OUTPUT_PATH}")
