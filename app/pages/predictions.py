import os

import streamlit as st

from utils.data_loader import build_prediction_features, get_player_gamelog, get_player_list


def render():
    st.title("🔮 Game Predictions")

    player_name = st.selectbox("Select a player", get_player_list())
    is_home = st.radio("Game location", ["Home", "Away"]) == "Home"
    rest_days = st.slider("Days of rest", 0, 5, 2)

    if st.button("Predict", type="primary"):
        model_exists = os.path.exists("models/points_predictor.pkl")

        if not model_exists:
            st.warning(
                "No trained model found. Run `python models/train.py` first "
                "after fetching and engineering your data."
            )
            return

        # Import here to avoid error if model file doesn't exist yet
        from models.predict import predict_points

        with st.spinner("Generating prediction..."):
            df = get_player_gamelog(player_name)
            features = build_prediction_features(df, is_home=is_home, rest_days=rest_days)
            predicted_pts = predict_points(features)

        st.success(f"Predicted points for **{player_name}**: **{predicted_pts:.1f} pts**")
        st.caption("Based on rolling averages, home/away split, and schedule context.")
