from fastapi import APIRouter, Depends, HTTPException, WebSocket, WebSocketDisconnect
from sqlalchemy.orm import Session
from typing import List, Dict
from datetime import datetime
import numpy as np

from app.core.database import get_db
from app.core.security import get_current_user
from app.models import IntentLog, User, EEGSession
from app.schemas import IntentPredictionRequest, IntentPredictionResponse
from app.services.ml_inference import classifier
from app.services.context_fusion import fusion_engine
from app.services.signal_processing import process_eeg_stream

router = APIRouter()

@router.post("/predict", response_model=IntentPredictionResponse)
async def predict_intent(
    request: IntentPredictionRequest,
    current_user: Dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Predict user intent from EEG data
    """
    try:
        # Convert EEG data to numpy array
        eeg_data = np.array(request.eeg_data)
        
        # Validate shape
        if eeg_data.shape != (8, 250):
            raise HTTPException(
                status_code=400,
                detail=f"Invalid EEG data shape. Expected (8, 250), got {eeg_data.shape}"
            )
        
        # Run ML inference
        neural_prediction = await classifier.predict(eeg_data)
        
        # Apply context fusion
        final_result = await fusion_engine.fuse_contexts(
            neural_intent=neural_prediction,
            visual_context=request.visual_context,
            temporal_context=request.temporal_context
        )
        
        # Log prediction
        intent_log = IntentLog(
            user_id=current_user['user_id'],
            predicted_intent=final_result['final_intent'],
            confidence=final_result['confidence'],
            context=request.dict(),
            action_taken=final_result['action'],
            timestamp=datetime.utcnow()
        )
        db.add(intent_log)
        db.commit()
        
        return IntentPredictionResponse(
            predicted_intent=final_result['final_intent'],
            confidence=final_result['confidence'],
            all_predictions=neural_prediction.get('all_predictions', []),
            action=final_result['action'],
            signal_quality=0.95,
            latency_ms=120
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/history")
async def get_intent_history(
    limit: int = 100,
    current_user: Dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Get user's intent prediction history
    """
    intents = db.query(IntentLog)\
        .filter(IntentLog.user_id == current_user['user_id'])\
        .order_by(IntentLog.timestamp.desc())\
        .limit(limit)\
        .all()
    
    return intents

@router.post("/feedback/{intent_log_id}")
async def submit_feedback(
    intent_log_id: str,
    was_correct: bool,
    actual_intent: str = None,
    current_user: Dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Submit user feedback on intent prediction
    """
    intent_log = db.query(IntentLog).filter(IntentLog.id == intent_log_id).first()
    
    if not intent_log:
        raise HTTPException(status_code=404, detail="Intent log not found")
    
    if str(intent_log.user_id) != current_user['user_id']:
        raise HTTPException(status_code=403, detail="Not authorized")
    
    # Update feedback
    intent_log.was_correct = was_correct
    if actual_intent:
        intent_log.actual_intent = actual_intent
    
    db.commit()
    
    return {"status": "success", "message": "Feedback recorded"}
