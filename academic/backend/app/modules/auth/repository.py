"""
Database operations for auth module
"""
from sqlalchemy.orm import Session
from app.modules.auth.models import User
from app.core.security import PasswordHandler
from typing import Optional


class UserRepository:
    """User repository for database operations"""
    
    @staticmethod
    def create_user(db: Session, email: str, full_name: str, password: str) -> User:
        """Create new user"""
        hashed_password = PasswordHandler.hash_password(password)
        user = User(
            email=email,
            full_name=full_name,
            hashed_password=hashed_password
        )
        db.add(user)
        db.commit()
        db.refresh(user)
        return user
    
    @staticmethod
    def get_user_by_email(db: Session, email: str) -> Optional[User]:
        """Get user by email"""
        return db.query(User).filter(User.email == email).first()
    
    @staticmethod
    def get_user_by_id(db: Session, user_id: str) -> Optional[User]:
        """Get user by ID"""
        return db.query(User).filter(User.id == user_id).first()
    
    @staticmethod
    def update_user(db: Session, user_id: str, **update_data) -> Optional[User]:
        """Update user"""
        db.query(User).filter(User.id == user_id).update(update_data)
        db.commit()
        return UserRepository.get_user_by_id(db, user_id)
    
    @staticmethod
    def delete_user(db: Session, user_id: str) -> bool:
        """Delete user"""
        db.query(User).filter(User.id == user_id).delete()
        db.commit()
        return True
