from pydantic_settings import BaseSettings
from typing import List

class Settings(BaseSettings):
    # FastAPI
    APP_NAME: str = "NeuroVision API"
    DEBUG: bool = True
    
    # Database
    DATABASE_URL: str = "postgresql://neurovision:password@localhost:5432/neurovision"
    TIMESCALE_URL: str = "postgresql://neurovision:password@localhost:5433/neurovision_timeseries"
    
    # Redis
    REDIS_URL: str = "redis://localhost:6379"
    
    # MongoDB
    MONGO_URL: str = "mongodb://neurovision:password@localhost:27017"
    
    # S3/MinIO
    S3_ENDPOINT: str = "http://localhost:9000"
    S3_ACCESS_KEY: str = "neurovision"
    S3_SECRET_KEY: str = "password"
    S3_BUCKET: str = "neurovision-models"
    
    # JWT
    SECRET_KEY: str = "your-secret-key-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # CORS
    ALLOWED_ORIGINS: List[str] = [
        "http://localhost:3000",
        "http://localhost:8000",
        "https://neurovision.app"
    ]
    
    # EEG Configuration
    EEG_SAMPLING_RATE: int = 250
    EEG_CHANNELS: int = 8
    EEG_WINDOW_SIZE: int = 250  # 1 second at 250Hz
    
    # ML Configuration
    MODEL_PATH: str = "./models/intent_classifier.h5"
    MIN_CONFIDENCE_THRESHOLD: float = 0.6
    
    # API
    API_V1_STR: str = "/api/v1"
    
    class Config:
        env_file = ".env"

settings = Settings()
