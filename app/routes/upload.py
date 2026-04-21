from fastapi import APIRouter, UploadFile, File, HTTPException
from app.services.dataset_service import save_dataset

router = APIRouter()

@router.post("/upload-dataset")
async def upload_dataset(file: UploadFile = File(...)):
    if not file:
        raise HTTPException(status_code=400, detail="No file provided")

    filename = await save_dataset(file)
    return {
        "filename": filename,
        "message": f"Dataset {filename} uploaded successfully"
    }
