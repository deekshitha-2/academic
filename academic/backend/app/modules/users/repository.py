"""User repository"""
from sqlalchemy.orm import Session
from app.modules.users.models import UserProfile
from typing import Optional


class UserProfileRepository:
    """User profile repository"""
    
    @staticmethod
    def create_profile(db: Session, user_id: str) -> UserProfile:
        """Create user profile"""
        profile = UserProfile(user_id=user_id)
        db.add(profile)
        db.commit()
        db.refresh(profile)
        return profile
    
    @staticmethod
    def get_profile(db: Session, user_id: str) -> Optional[UserProfile]:
        """Get user profile"""
        return db.query(UserProfile).filter(UserProfile.user_id == user_id).first()
    
    @staticmethod
    def update_profile(db: Session, user_id: str, **update_data) -> Optional[UserProfile]:
        """Update user profile"""
        db.query(UserProfile).filter(UserProfile.user_id == user_id).update(update_data)
        db.commit()
        return UserProfileRepository.get_profile(db, user_id)
