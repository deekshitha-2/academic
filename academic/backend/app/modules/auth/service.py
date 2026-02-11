"""
Business logic for auth module
"""
from datetime import timedelta
from sqlalchemy.orm import Session
from app.modules.auth.repository import UserRepository
from app.modules.auth.models import User
from app.core.security import PasswordHandler, JWTHandler
from typing import Optional, Dict, Any


class AuthService:
    """Authentication service"""
    
    @staticmethod
    def register_user(db: Session, email: str, full_name: str, password: str) -> Optional[User]:
        """Register new user"""
        # Check if user exists
        existing_user = UserRepository.get_user_by_email(db, email)
        if existing_user:
            return None
        
        # Create user
        user = UserRepository.create_user(db, email, full_name, password)
        return user
    
    @staticmethod
    def authenticate_user(db: Session, email: str, password: str) -> Optional[User]:
        """Authenticate user"""
        user = UserRepository.get_user_by_email(db, email)
        if not user or not PasswordHandler.verify_password(password, user.hashed_password):
            return None
        return user
    
    @staticmethod
    def create_tokens(user_id: str) -> Dict[str, str]:
        """Create access and refresh tokens"""
        access_token = JWTHandler.create_token(
            data={"sub": str(user_id), "type": "access"},
            expires_delta=timedelta(minutes=30)
        )
        refresh_token = JWTHandler.create_token(
            data={"sub": str(user_id), "type": "refresh"},
            expires_delta=timedelta(days=7)
        )
        return {
            "access_token": access_token,
            "refresh_token": refresh_token,
            "token_type": "bearer"
        }
