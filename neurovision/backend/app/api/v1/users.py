from fastapi import APIRouter, Depends, HTTPException

from app.core.security import get_current_user

router = APIRouter()

@router.get("/me")
async def get_current_user_profile(current_user: dict = Depends(get_current_user)):
    """Get current user profile"""
    return {
        "id": current_user['user_id'],
        "email": "user@example.com",
        "username": "neurovision_user",
        "full_name": "NeuroVision User",
        "avatar_url": None,
        "is_verified": True,
        "role": "user"
    }
