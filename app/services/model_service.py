import os
import json
from fastapi import HTTPException
from datetime import datetime

MODELS_DIR = "saved_models"
CONFIG_FILE = "saved_models/model_config.json"

def get_model_metadata():
    """Retrieves the current model configurations and active model reference."""
    if not os.path.exists(CONFIG_FILE):
        # Initialize config if it doesn't exist
        return {"active_model": None, "models": {}}

    try:
        with open(CONFIG_FILE, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return {"active_model": None, "models": {}}

def save_model_metadata(config):
    """Saves the model configurations to a JSON file."""
    os.makedirs(MODELS_DIR, exist_ok=True)
    with open(CONFIG_FILE, "w") as f:
        json.dump(config, f, indent=4)

def list_models():
    """Lists all available models with their metadata."""
    config = get_model_metadata()
    models_list = []

    # We rely on the config for metadata, but we also verify the files exist
    for model_name, metadata in config["models"].items():
        if os.path.exists(os.path.join(MODELS_DIR, model_name)):
            models_list.append({
                "model_name": model_name,
                "version": metadata.get("version"),
                "accuracy": metadata.get("accuracy"),
                "timestamp": metadata.get("timestamp"),
                "is_active": model_name == config["active_model"]
            })

    return models_list

def set_active_model(model_name: str):
    """Sets a specific model as the active one for predictions."""
    if not os.path.exists(os.path.join(MODELS_DIR, model_name)):
        raise HTTPException(status_code=404, detail="Model file not found")

    config = get_model_metadata()
    config["active_model"] = model_name
    save_model_metadata(config)

    return {"message": f"Model {model_name} is now active", "active_model": model_name}

def record_model_training(version: int, accuracy: float, filename: str):
    """Helper to record metadata when a new model is trained."""
    config = get_model_metadata()
    config["models"][filename] = {
        "version": version,
        "accuracy": accuracy,
        "timestamp": datetime.now().isoformat()
    }
    # Auto-set new model as active (typical MLOps behavior)
    config["active_model"] = filename
    save_model_metadata(config)
