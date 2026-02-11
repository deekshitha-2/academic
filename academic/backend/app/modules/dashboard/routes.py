"""Dashboard routes"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.modules.dashboard.schemas import UserDashboard
from app.modules.dashboard.service import DashboardService
from app.infrastructure.database import get_db

router = APIRouter()


@router.get("/me", response_model=UserDashboard)
async def get_dashboard(db: Session = Depends(get_db)):
    """Get user dashboard"""
    # TODO: Get user_id from request.state.user
    user_id = "placeholder"
    dashboard = DashboardService.get_user_dashboard(db, user_id)
    return dashboard
