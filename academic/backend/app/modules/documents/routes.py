"""Document routes"""
from fastapi import APIRouter, Depends, HTTPException, File, UploadFile, status
from sqlalchemy.orm import Session
from app.modules.documents.schemas import DocumentResponse
from app.modules.documents.service import DocumentService
from app.infrastructure.database import get_db
from typing import List

router = APIRouter()


@router.post("/upload", response_model=DocumentResponse)
async def upload_document(file: UploadFile = File(...), db: Session = Depends(get_db)):
    """Upload document"""
    # TODO: Get user_id from request.state.user
    user_id = "placeholder"
    contents = await file.read()
    doc = DocumentService.upload_document(db, user_id, file.filename, contents, file.content_type)
    return doc


@router.get("", response_model=List[DocumentResponse])
async def get_documents(db: Session = Depends(get_db)):
    """Get user documents"""
    # TODO: Get user_id from request.state.user
    user_id = "placeholder"
    docs = DocumentService.get_user_documents(db, user_id)
    return docs


@router.delete("/{doc_id}")
async def delete_document(doc_id: str, db: Session = Depends(get_db)):
    """Delete document"""
    # TODO: Get user_id from request.state.user
    user_id = "placeholder"
    success = DocumentService.delete_document(db, user_id, doc_id)
    if not success:
        raise HTTPException(status_code=404, detail="Document not found")
    return {"detail": "Document deleted"}
