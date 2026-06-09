"""
fetch_data.py
-------------
Pulls player game logs from nba_api and saves them to data/raw/.
Run once to build your training dataset.

Usage:
    python data/fetch_data.py
"""

import time
import pandas as pd
from nba_api.stats.endpoints import playergamelog
from nba_api.stats.static import players

SEASONS = ["2022-23", "2023-24", "2024-25"]
OUTPUT_PATH = "data/raw/player_gamelogs.csv"


def fetch_all_player_logs(seasons: list) -> pd.DataFrame:
    active_players = players.get_active_players()
    all_data = []

    for i, player in enumerate(active_players):
        print(f"[{i+1}/{len(active_players)}] Fetching {player['full_name']}...")
        for season in seasons:
            try:
                log = playergamelog.PlayerGameLog(
                    player_id=player["id"],
                    season=season
                )
                df = log.get_data_frames()[0]
                df["player_name"] = player["full_name"]
                df["player_id"] = player["id"]
                all_data.append(df)
                time.sleep(0.6)  # Respect NBA.com rate limits
            except Exception as e:
                print(f"  Warning: Skipped {player['full_name']} ({season}): {e}")

    return pd.concat(all_data, ignore_index=True)


if __name__ == "__main__":
    print("Fetching NBA player game logs...")
    df = fetch_all_player_logs(SEASONS)
    df.to_csv(OUTPUT_PATH, index=False)
    print(f"\nDone! Saved {len(df):,} rows to {OUTPUT_PATH}")
