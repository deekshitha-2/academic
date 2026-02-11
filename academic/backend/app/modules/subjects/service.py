"""Subject service"""
from sqlalchemy.orm import Session
from app.modules.subjects.repository import SubjectRepository


class SubjectService:
    """Subject service"""
    
    @staticmethod
    def create_subject(db: Session, name: str, code: str, description: str = None):
        """Create subject"""
        return SubjectRepository.create_subject(db, name, code, description)
    
    @staticmethod
    def get_subject(db: Session, subject_id: str):
        """Get subject"""
        return SubjectRepository.get_subject(db, subject_id)
    
    @staticmethod
    def get_all_subjects(db: Session):
        """Get all subjects"""
        return SubjectRepository.get_all_subjects(db)
    
    @staticmethod
    def update_subject(db: Session, subject_id: str, **update_data):
        """Update subject"""
        return SubjectRepository.update_subject(db, subject_id, **update_data)
    
    @staticmethod
    def delete_subject(db: Session, subject_id: str):
        """Delete subject"""
        return SubjectRepository.delete_subject(db, subject_id)
