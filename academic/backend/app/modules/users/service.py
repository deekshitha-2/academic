"""User service"""
from sqlalchemy.orm import Session
from app.modules.users.repository import UserProfileRepository


class UserService:
    """User service"""
    
    @staticmethod
    def get_user_profile(db: Session, user_id: str):
        """Get user profile"""
        return UserProfileRepository.get_profile(db, user_id)
    
    @staticmethod
    def update_user_profile(db: Session, user_id: str, **update_data):
        """Update user profile"""
        return UserProfileRepository.update_profile(db, user_id, **update_data)
