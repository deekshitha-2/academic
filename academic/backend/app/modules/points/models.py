"""Points model"""
from sqlalchemy import Column, String, Integer, DateTime, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime
import uuid
from app.infrastructure.database import Base


class PointsTransaction(Base):
    """Points transaction model"""
    __tablename__ = "points_transactions"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    points = Column(Integer, nullable=False)
    reason = Column(String(255))  # exam_passed, question_correct, etc.
    created_at = Column(DateTime, default=datetime.utcnow)
