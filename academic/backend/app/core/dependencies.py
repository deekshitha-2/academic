"""
FastAPI dependency injection
"""
from typing import Generator
from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.infrastructure.database import get_db
from app.core.security import JWTHandler
from app.core.logger import logger


async def get_current_user(token: str = Depends(lambda: None)) -> dict:
    """Get current user from JWT token"""
    if not token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated"
        )
    
    payload = JWTHandler.verify_token(token)
    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token"
        )
    
    return payload


def get_db_session() -> Generator[Session, None, None]:
    """Get database session"""
    db = get_db()
    try:
        yield db
    finally:
        db.close()
