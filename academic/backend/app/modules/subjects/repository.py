"""Subject repository"""
from sqlalchemy.orm import Session
from app.modules.subjects.models import Subject
from typing import Optional, List


class SubjectRepository:
    """Subject repository"""
    
    @staticmethod
    def create_subject(db: Session, name: str, code: str, description: Optional[str] = None) -> Subject:
        """Create subject"""
        subject = Subject(name=name, code=code, description=description)
        db.add(subject)
        db.commit()
        db.refresh(subject)
        return subject
    
    @staticmethod
    def get_subject(db: Session, subject_id: str) -> Optional[Subject]:
        """Get subject by ID"""
        return db.query(Subject).filter(Subject.id == subject_id).first()
    
    @staticmethod
    def get_all_subjects(db: Session) -> List[Subject]:
        """Get all subjects"""
        return db.query(Subject).all()
    
    @staticmethod
    def update_subject(db: Session, subject_id: str, **update_data) -> Optional[Subject]:
        """Update subject"""
        db.query(Subject).filter(Subject.id == subject_id).update(update_data)
        db.commit()
        return SubjectRepository.get_subject(db, subject_id)
    
    @staticmethod
    def delete_subject(db: Session, subject_id: str) -> bool:
        """Delete subject"""
        db.query(Subject).filter(Subject.id == subject_id).delete()
        db.commit()
        return True
