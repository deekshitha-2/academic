"""Career routes"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.modules.career.schemas import CareerScoreResponse
from app.modules.career.service import CareerService
from app.infrastructure.database import get_db

router = APIRouter()


@router.get("/me", response_model=CareerScoreResponse)
async def get_career_score(db: Session = Depends(get_db)):
    """Get user career score"""
    # TODO: Get user_id from request.state.user
    user_id = "placeholder"
    score = CareerService.get_career_score(db, user_id)
    return score


@router.post("/me/recalculate", response_model=CareerScoreResponse)
async def recalculate_career_score(db: Session = Depends(get_db)):
    """Recalculate career score"""
    # TODO: Get user_id from request.state.user
    user_id = "placeholder"
    score = CareerService.calculate_career_score(db, user_id)
    return score
