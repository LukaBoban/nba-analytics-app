"""
predict.py
----------
Loads a trained model and generates predictions.
"""

import joblib
import pandas as pd

MODEL_PATH = "models/points_predictor.pkl"

FEATURE_COLS = [
    "pts_avg_3", "pts_avg_5", "pts_avg_10",
    "reb_avg_5", "ast_avg_5",
    "fg_pct_avg_5", "min_avg_5",
    "is_home", "rest_days", "is_back_to_back",
    "pts_season_avg",
]


def load_model():
    return joblib.load(MODEL_PATH)


def predict_points(features: dict) -> float:
    """
    Predict points for a single player game.

    Args:
        features: dict with keys matching FEATURE_COLS

    Returns:
        Predicted points (float)
    """
    model = load_model()
    df = pd.DataFrame([features])[FEATURE_COLS]
    return float(model.predict(df)[0])
