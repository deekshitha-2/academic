"""Document service"""
from sqlalchemy.orm import Session
from app.modules.documents.repository import DocumentRepository
from app.infrastructure.storage import storage_client


class DocumentService:
    """Document service"""
    
    @staticmethod
    def upload_document(db: Session, user_id: str, file_name: str, file_data: bytes, file_type: str):
        """Upload document"""
        # Upload to MinIO
        object_name = f"{user_id}/{file_name}"
        from io import BytesIO
        file_size = len(file_data)
        storage_client.upload_object(object_name, BytesIO(file_data), file_size, file_type)
        
        # Save to database
        doc = DocumentRepository.create_document(db, user_id, file_name, object_name, file_type, str(file_size))
        return doc
    
    @staticmethod
    def get_user_documents(db: Session, user_id: str):
        """Get user documents"""
        return DocumentRepository.get_user_documents(db, user_id)
    
    @staticmethod
    def delete_document(db: Session, user_id: str, doc_id: str):
        """Delete document"""
        doc = db.query(Document).filter(Document.id == doc_id, Document.user_id == user_id).first()
        if doc:
            storage_client.delete_file(doc.file_path)
            DocumentRepository.delete_document(db, doc_id)
        return doc is not None
