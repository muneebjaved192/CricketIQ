from fastapi import APIRouter

from backend.schemas import MatchPredictionRequest
from backend.services.prediction import predict_winner

router = APIRouter(tags=["Prediction"])


@router.post("/predict")
def predict_match(data: MatchPredictionRequest):
    return predict_winner(data)
