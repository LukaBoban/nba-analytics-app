"""
train.py
--------
Trains an XGBoost model to predict player points.
Saves the trained model to models/points_predictor.pkl

Usage:
    python models/train.py
"""

import joblib
import numpy as np
import pandas as pd
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import TimeSeriesSplit
from xgboost import XGBRegressor

DATA_PATH = "data/processed/features.csv"
MODEL_PATH = "models/points_predictor.pkl"

FEATURE_COLS = [
    "pts_avg_3", "pts_avg_5", "pts_avg_10",
    "reb_avg_5", "ast_avg_5",
    "fg_pct_avg_5", "min_avg_5",
    "is_home", "rest_days", "is_back_to_back",
    "pts_season_avg",
]
TARGET_COL = "PTS"


def train_model(df: pd.DataFrame):
    df = df.dropna(subset=FEATURE_COLS + [TARGET_COL])

    X = df[FEATURE_COLS]
    y = df[TARGET_COL]

    # Time-series cross-validation — no shuffling
    tscv = TimeSeriesSplit(n_splits=5)
    mae_scores = []

    print("Running time-series cross-validation...")
    for fold, (train_idx, val_idx) in enumerate(tscv.split(X)):
        X_train, X_val = X.iloc[train_idx], X.iloc[val_idx]
        y_train, y_val = y.iloc[train_idx], y.iloc[val_idx]

        model = XGBRegressor(
            n_estimators=300,
            learning_rate=0.05,
            max_depth=4,
            subsample=0.8,
            colsample_bytree=0.8,
            random_state=42,
            verbosity=0,
        )
        model.fit(X_train, y_train, eval_set=[(X_val, y_val)], verbose=False)
        preds = model.predict(X_val)
        mae = mean_absolute_error(y_val, preds)
        mae_scores.append(mae)
        print(f"  Fold {fold+1}: MAE = {mae:.2f} pts")

    print(f"\nMean MAE across folds: {np.mean(mae_scores):.2f} pts")

    # Final model trained on all data
    print("\nTraining final model on full dataset...")
    final_model = XGBRegressor(
        n_estimators=300,
        learning_rate=0.05,
        max_depth=4,
        subsample=0.8,
        colsample_bytree=0.8,
        random_state=42,
        verbosity=0,
    )
    final_model.fit(X, y)
    joblib.dump(final_model, MODEL_PATH)
    print(f"Model saved to {MODEL_PATH}")

    return final_model


if __name__ == "__main__":
    print("Loading features...")
    df = pd.read_csv(DATA_PATH)
    train_model(df)
