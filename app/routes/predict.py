from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List
from app.services.prediction_service import make_prediction

router = APIRouter()

class PredictionRequest(BaseModel):
    features: List[float]

@router.post("/predict")
async def predict(request: PredictionRequest):
    if not request.features:
        raise HTTPException(status_code=400, detail="Features list cannot be empty")

    result = make_prediction(request.features)
    return result
