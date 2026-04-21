import os
import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression, LinearRegression
from sklearn.metrics import accuracy_score, r2_score
from fastapi import HTTPException
from app.services.model_service import record_model_training

MODELS_DIR = "saved_models"
DATA_DIR = "data"

def get_next_model_version():
    os.makedirs(MODELS_DIR, exist_ok=True)
    existing_models = [f for f in os.listdir(MODELS_DIR) if f.startswith("model_v") and f.endswith(".pkl")]

    if not existing_models:
        return 1

    versions = []
    for f in existing_models:
        try:
            # Extract version number from model_vX.pkl
            version = int(f.replace("model_v", "").replace(".pkl", ""))
            versions.append(version)
        except ValueError:
            continue

    return max(versions) + 1 if versions else 1

def train_model(dataset_filename: str):
    # 1. Load Dataset
    file_path = os.path.join(DATA_DIR, dataset_filename)
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="Dataset file not found")

    df = pd.read_csv(file_path)
    if df.empty:
        raise HTTPException(status_code=400, detail="Dataset is empty")

    # 2. Feature/Target Split
    # Assume last column is the target
    X = df.iloc[:, :-1]
    y = df.iloc[:, -1]

    # 3. Train/Test Split (80/20)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # 4. Model Selection
    # If target has few unique values or is integer/object, treat as classification
    if y.nunique() <<  20 or y.dtype == 'object' or 'int' in str(y.dtype):
        model = LogisticRegression(max_iter=1000)
        is_classification = True
    else:
        model = LinearRegression()
        is_classification = False

    model.fit(X_train, y_train)

    # 5. Evaluation
    predictions = model.predict(X_test)
    if is_classification:
        metric_value = accuracy_score(y_test, predictions)
        metric_name = "accuracy"
    else:
        metric_value = r2_score(y_test, predictions)
        metric_name = "r2_score"

    # 6. Versioning and Storage
    version = get_next_model_version()
    model_filename = f"model_v{version}.pkl"
    model_path = os.path.join(MODELS_DIR, model_filename)

    joblib.dump(model, model_path)

    # Record metadata in model management system
    record_model_training(version, float(metric_value), model_filename)

    return {
        "version": version,
        "model_filename": model_filename,
        "metric_name": metric_name,
        "metric_value": float(metric_value)
    }
