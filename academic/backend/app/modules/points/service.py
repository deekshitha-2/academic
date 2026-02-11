"""Points service"""
from sqlalchemy.orm import Session
from app.modules.points.models import PointsTransaction


class PointsService:
    """Points service for gamification"""
    
    @staticmethod
    def add_points(db: Session, user_id: str, points: int, reason: str = None):
        """Add points to user"""
        transaction = PointsTransaction(user_id=user_id, points=points, reason=reason)
        db.add(transaction)
        
        # Update user profile total points
        from app.modules.users.models import UserProfile
        profile = db.query(UserProfile).filter(UserProfile.user_id == user_id).first()
        if profile:
            profile.total_points += points
        
        db.commit()
        db.refresh(transaction)
        return transaction
    
    @staticmethod
    def get_user_points(db: Session, user_id: str):
        """Get user total points"""
        from app.modules.users.models import UserProfile
        profile = db.query(UserProfile).filter(UserProfile.user_id == user_id).first()
        return profile.total_points if profile else 0
    
    @staticmethod
    def get_points_history(db: Session, user_id: str):
        """Get user points history"""
        return db.query(PointsTransaction).filter(PointsTransaction.user_id == user_id).all()
