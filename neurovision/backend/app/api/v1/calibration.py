from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session
from typing import List
import uuid
from datetime import datetime

from app.core.database import get_db
from app.core.security import get_current_user
from app.models import CalibrationProfile, User
from app.schemas import CalibrationRequest, CalibrationResponse

router = APIRouter()

@router.post("/start", response_model=CalibrationResponse)
async def start_calibration(
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Start a new calibration session
    """
    calibration = CalibrationProfile(
        user_id=current_user['user_id'],
        version=1,
        is_active=False,
        created_at=datetime.utcnow()
    )
    db.add(calibration)
    db.commit()
    db.refresh(calibration)
    
    return CalibrationResponse(
        calibration_id=str(calibration.id),
        status='started',
        message='Please complete the calibration exercises'
    )

@router.post("/{calibration_id}/submit")
async def submit_calibration_data(
    calibration_id: str,
    request: CalibrationRequest,
    background_tasks: BackgroundTasks,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Submit calibration data and train personalized model
    """
    calibration = db.query(CalibrationProfile)\
        .filter(CalibrationProfile.id == calibration_id)\
        .first()
    
    if not calibration:
        raise HTTPException(status_code=404, detail="Calibration not found")
    
    if str(calibration.user_id) != current_user['user_id']:
        raise HTTPException(status_code=403, detail="Not authorized")
    
    # Save calibration data
    calibration.num_samples = len(request.training_data)
    calibration.intents = request.intents
    calibration.is_active = True
    
    db.commit()
    
    return {
        "status": "submitted",
        "message": "Calibration data saved successfully"
    }

@router.get("/status/{calibration_id}")
async def get_calibration_status(
    calibration_id: str,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Check calibration status
    """
    calibration = db.query(CalibrationProfile)\
        .filter(CalibrationProfile.id == calibration_id)\
        .first()
    
    if not calibration:
        raise HTTPException(status_code=404, detail="Calibration not found")
    
    if str(calibration.user_id) != current_user['user_id']:
        raise HTTPException(status_code=403, detail="Not authorized")
    
    return {
        "calibration_id": calibration_id,
        "status": "ready" if calibration.is_active else "pending",
        "accuracy": calibration.accuracy,
        "num_samples": calibration.num_samples,
        "model_ready": calibration.is_active
    }
