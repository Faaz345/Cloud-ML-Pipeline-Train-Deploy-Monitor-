import os
from fastapi import APIRouter, HTTPException
from app.services.training_service import train_model

router = APIRouter()

def get_latest_dataset():
    data_dir = "data"
    if not os.path.exists(data_dir) or not os.listdir(data_dir):
        raise HTTPException(status_code=404, detail="No datasets found. Please upload a CSV first.")

    # Get the most recently modified file in the data directory
    files = [os.path.join(data_dir, f) for f in os.listdir(data_dir) if f.endswith(".csv")]
    if not files:
        raise HTTPException(status_code=404, detail="No CSV datasets found.")

    latest_file = max(files, key=os.path.getmtime)
    return os.path.basename(latest_file)

@router.post("/train-model")
async def train_model_endpoint():
    # 1. Get the latest dataset filename
    dataset_filename = get_latest_dataset()

    # 2. Call the training service
    result = train_model(dataset_filename)

    return {
        "model_version": result["version"],
        "accuracy": result["metric_value"],
        "metric": result["metric_name"],
        "message": f"Model v{result['version']} trained successfully using {dataset_filename}"
    }
