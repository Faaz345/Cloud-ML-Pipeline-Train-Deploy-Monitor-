import os
from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    APP_NAME: str = "Cloud-ML-Pipeline"
    DEBUG: bool = False
    API_PORT: int = 8000

    # Path configurations
    DATA_DIR: str = "data"
    MODELS_DIR: str = "saved_models"
    LOGS_DIR: str = "logs"

    # ML settings
    TEST_SIZE: float = 0.2
    RANDOM_STATE: int = 42

    class Config:
        env_file = ".env"

settings = Settings()
