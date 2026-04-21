import os
import joblib
import numpy as np
from fastapi import HTTPException
from app.services.logging_service import log_prediction
from app.services.model_service import get_model_metadata

MODELS_DIR = "saved_models"

def get_latest_model_path():
    # We now use the model_service configuration to find the active model
    config = get_model_metadata()
    active_model = config.get("active_model")

    if not active_model:
        # Fallback: if no active model set, try to find the latest versioned file
        if not os.path.exists(MODELS_DIR) or not os.listdir(MODELS_DIR):
            raise HTTPException(status_code=404, detail="No trained models found. Please train a model first.")

        models = [f for f in os.listdir(MODELS_DIR) if f.startswith("model_v") and f.endswith(".pkl")]
        if not models:
            raise HTTPException(status_code=404, detail="No trained models found.")

        def extract_version(filename):
            try:
                return int(filename.replace("model_v", "").replace(".pkl", ""))
            except ValueError:
                return -1

        active_model = max(models, key=extract_version)

    return os.path.join(MODELS_DIR, active_model)

def make_prediction(features: list):
    # 1. Load latest model
    model_path = get_latest_model_path()
    model = joblib.load(model_path)

    # 2. Validate feature count
    # For sklearn models, n_features_in_ is available for models that have been fit
    expected_features = getattr(model, "n_features_in_", None)
    if expected_features is not None and len(features) != expected_features:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid feature count. Expected {expected_features}, got {len(features)}."
        )

    # 3. Predict
    data = np.array(features).reshape(1, -1)
    prediction = model.predict(data)
    prediction_value = prediction[0]

    # Log the prediction
    log_prediction(features, prediction_value)

    return {
        "prediction": prediction_value,
        "model_used": os.path.basename(model_path)
    }
