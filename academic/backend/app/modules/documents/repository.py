"""Document repository"""
from sqlalchemy.orm import Session
from app.modules.documents.models import Document
from typing import List


class DocumentRepository:
    """Document repository"""
    
    @staticmethod
    def create_document(db: Session, user_id: str, file_name: str, file_path: str, file_type: str, file_size: str) -> Document:
        """Create document"""
        doc = Document(user_id=user_id, file_name=file_name, file_path=file_path, file_type=file_type, file_size=file_size)
        db.add(doc)
        db.commit()
        db.refresh(doc)
        return doc
    
    @staticmethod
    def get_user_documents(db: Session, user_id: str) -> List[Document]:
        """Get user documents"""
        return db.query(Document).filter(Document.user_id == user_id).all()
    
    @staticmethod
    def delete_document(db: Session, doc_id: str) -> bool:
        """Delete document"""
        db.query(Document).filter(Document.id == doc_id).delete()
        db.commit()
        return True
