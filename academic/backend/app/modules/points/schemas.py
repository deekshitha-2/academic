"""Points schemas"""
from pydantic import BaseModel
from datetime import datetime


class PointsTransactionResponse(BaseModel):
    """Points transaction response"""
    id: str
    user_id: str
    points: int
    reason: str
    created_at: datetime
    
    class Config:
        from_attributes = True
