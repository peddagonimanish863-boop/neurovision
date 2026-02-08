from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime

from app.core.database import get_db
from app.core.security import get_current_user
from app.models import EEGSession

router = APIRouter()

@router.post("/sessions/start")
async def start_eeg_session(
    session_type: str = "live",
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Start a new EEG recording session"""
    
    session = EEGSession(
        user_id=current_user['user_id'],
        session_type=session_type,
        start_time=datetime.utcnow()
    )
    
    db.add(session)
    db.commit()
    db.refresh(session)
    
    return {
        "session_id": str(session.id),
        "status": "started",
        "start_time": session.start_time.isoformat()
    }

@router.get("/sessions/{session_id}")
async def get_session(
    session_id: str,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get session details"""
    
    session = db.query(EEGSession)\
        .filter(EEGSession.id == session_id)\
        .first()
    
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    
    if str(session.user_id) != current_user['user_id']:
        raise HTTPException(status_code=403, detail="Not authorized")
    
    return {
        "session_id": str(session.id),
        "session_type": session.session_type,
        "start_time": session.start_time.isoformat(),
        "duration_seconds": session.duration_seconds,
        "num_samples": session.num_samples,
        "quality_score": session.quality_score
    }

@router.post("/data")
async def upload_eeg_data(
    session_id: str,
    eeg_chunk: list,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Upload EEG data chunk"""
    
    session = db.query(EEGSession)\
        .filter(EEGSession.id == session_id)\
        .first()
    
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    
    if str(session.user_id) != current_user['user_id']:
        raise HTTPException(status_code=403, detail="Not authorized")
    
    # TODO: Save to TimescaleDB
    
    return {"status": "success", "samples_recorded": len(eeg_chunk)}
