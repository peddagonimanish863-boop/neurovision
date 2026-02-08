from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime

# User Schemas
class UserBase(BaseModel):
    email: EmailStr
    username: str
    full_name: Optional[str] = None

class UserCreate(UserBase):
    password: str

class UserResponse(UserBase):
    id: str
    is_active: bool
    is_verified: bool
    role: str
    created_at: datetime
    
    class Config:
        from_attributes = True

# EEG Data Schemas
class EEGDataRequest(BaseModel):
    eeg_data: List[List[float]]
    sample_rate: int = 250
    timestamp: Optional[datetime] = None

class EEGDataResponse(BaseModel):
    filtered_data: List[List[float]]
    features: dict
    quality_score: float

# Intent Prediction Schemas
class IntentPredictionRequest(BaseModel):
    eeg_data: List[List[float]]
    session_id: Optional[str] = None
    visual_context: Optional[dict] = None
    temporal_context: Optional[dict] = None

class IntentPredictionResponse(BaseModel):
    predicted_intent: str
    confidence: float
    all_predictions: List[dict]
    action: str
    signal_quality: float
    latency_ms: int

# Calibration Schemas
class CalibrationRequest(BaseModel):
    training_data: List[dict]  # List of EEG samples with intents
    intents: List[str]

class CalibrationResponse(BaseModel):
    calibration_id: str
    status: str
    message: str

# Analytics Schemas
class AnalyticsOverviewResponse(BaseModel):
    avg_accuracy: float
    total_intents: int
    calibration_count: int
    accuracy_over_time: List[dict]
    intent_distribution: List[dict]
    daily_sessions: List[dict]
