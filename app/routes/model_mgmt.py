from fastapi import APIRouter, HTTPException
from app.services.model_service import list_models, set_active_model

router = APIRouter()

@router.get("/models")
async def get_models():
    models = list_models()
    return {
        "available_models": models,
        "count": len(models)
    }

@router.post("/set-active-model")
async def active_model(model_name: str):
    # Note: In a real API we'd use a Pydantic model for the body,
    # but for simplicity here we use a query param or basic string
    result = set_active_model(model_name)
    return result
