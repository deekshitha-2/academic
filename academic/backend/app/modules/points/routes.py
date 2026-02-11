"""Points routes"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.modules.points.schemas import PointsTransactionResponse
from app.modules.points.service import PointsService
from app.infrastructure.database import get_db
from typing import List

router = APIRouter()


@router.get("/me", response_model=int)
async def get_user_points(db: Session = Depends(get_db)):
    """Get user total points"""
    # TODO: Get user_id from request.state.user
    user_id = "placeholder"
    points = PointsService.get_user_points(db, user_id)
    return points


@router.get("/me/history", response_model=List[PointsTransactionResponse])
async def get_points_history(db: Session = Depends(get_db)):
    """Get user points history"""
    # TODO: Get user_id from request.state.user
    user_id = "placeholder"
    history = PointsService.get_points_history(db, user_id)
    return history
