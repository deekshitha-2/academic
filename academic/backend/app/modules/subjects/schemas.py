"""Subject schemas"""
from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class SubjectCreate(BaseModel):
    """Create subject"""
    name: str
    description: Optional[str] = None
    code: str


class SubjectUpdate(BaseModel):
    """Update subject"""
    name: Optional[str] = None
    description: Optional[str] = None


class SubjectResponse(BaseModel):
    """Subject response"""
    id: str
    name: str
    description: Optional[str] = None
    code: str
    created_at: datetime
    
    class Config:
        from_attributes = True
