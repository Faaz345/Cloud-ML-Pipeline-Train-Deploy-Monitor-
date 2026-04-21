from fastapi import APIRouter
from app.services.logging_service import get_all_logs

router = APIRouter()

@router.get("/logs")
async def view_logs():
    logs = get_all_logs()
    return {
        "total_predictions": len(logs),
        "logs": logs
    }
