import logging

import joblib
import pandas as pd
from fastapi import HTTPException

from backend.config import MODEL_PATH

logger = logging.getLogger(__name__)

try:
    model = joblib.load(MODEL_PATH)
except Exception:
    logger.exception("Could not load the trained model from %s", MODEL_PATH)
    raise


def predict_winner(data):
    if data.Team1 == data.Team2:
        raise HTTPException(status_code=400, detail="Please select two different teams.")

    if data.Toss_Winner not in (data.Team1, data.Team2):
        raise HTTPException(status_code=400, detail="Toss winner must be one of the playing teams.")

    try:
        features = pd.DataFrame([data.model_dump()]).astype(str)
        swapped = features.assign(Team1=features["Team2"], Team2=features["Team1"])
        probabilities = (model.predict_proba(features)[0] + model.predict_proba(swapped)[0]) / 2
        scores = dict(zip(model.named_steps["classifier"].classes_, probabilities))
    except Exception as error:
        logger.exception("Prediction failed")
        raise HTTPException(status_code=500, detail="Prediction failed.") from error

    team1_score = float(scores.get(data.Team1, 0.0))
    team2_score = float(scores.get(data.Team2, 0.0))
    total_score = team1_score + team2_score

    if total_score == 0:
        raise HTTPException(status_code=400, detail="Model could not calculate scores for these teams.")

    return {
        "match": f"{data.Team1} vs {data.Team2}",
        "predicted_winner": data.Team1 if team1_score >= team2_score else data.Team2,
        "team1": data.Team1,
        "team1_relative_score": round(team1_score / total_score * 100, 2),
        "team2": data.Team2,
        "team2_relative_score": round(team2_score / total_score * 100, 2),
        "note": "Relative model scores, not calibrated winning probabilities."
    }
