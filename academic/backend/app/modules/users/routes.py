"""User routes"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.modules.users.schemas import UserProfileResponse, UserProfileUpdate
from app.modules.users.service import UserService
from app.infrastructure.database import get_db

router = APIRouter()


@router.get("/me", response_model=UserProfileResponse)
async def get_profile(db: Session = Depends(get_db)):
    """Get current user profile"""
    # TODO: Get user_id from request.state.user
    user_id = "placeholder"
    profile = UserService.get_user_profile(db, user_id)
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found")
    return profile


@router.put("/me", response_model=UserProfileResponse)
async def update_profile(data: UserProfileUpdate, db: Session = Depends(get_db)):
    """Update current user profile"""
    # TODO: Get user_id from request.state.user
    user_id = "placeholder"
    profile = UserService.update_user_profile(db, user_id, **data.dict(exclude_unset=True))
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found")
    return profile
