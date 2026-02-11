"""Exam routes"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.modules.exams.schemas import ExamCreate, ExamResponse, QuestionCreate, QuestionResponse, ExamAttemptResponse, ResponseCreate
from app.modules.exams.service import ExamService
from app.infrastructure.database import get_db
from typing import List

router = APIRouter()


@router.post("", response_model=ExamResponse)
async def create_exam(data: ExamCreate, db: Session = Depends(get_db)):
    """Create exam"""
    exam = ExamService.create_exam(db, data.subject_id, data.title, data.description, data.duration_minutes)
    return exam


@router.get("", response_model=List[ExamResponse])
async def get_exams(db: Session = Depends(get_db)):
    """Get all exams"""
    exams = ExamService.get_all_exams(db)
    return exams


@router.get("/{exam_id}", response_model=ExamResponse)
async def get_exam(exam_id: str, db: Session = Depends(get_db)):
    """Get exam"""
    exam = ExamService.get_exam(db, exam_id)
    if not exam:
        raise HTTPException(status_code=404, detail="Exam not found")
    return exam


@router.post("/{exam_id}/questions", response_model=QuestionResponse)
async def add_question(exam_id: str, data: QuestionCreate, db: Session = Depends(get_db)):
    """Add question to exam"""
    question = ExamService.add_question(db, exam_id, data.question_text, data.correct_answer, **data.dict(exclude_unset=True))
    return question


@router.get("/{exam_id}/questions", response_model=List[QuestionResponse])
async def get_exam_questions(exam_id: str, db: Session = Depends(get_db)):
    """Get exam questions"""
    questions = ExamService.get_exam_questions(db, exam_id)
    return questions


@router.post("/{exam_id}/start", response_model=ExamAttemptResponse)
async def start_exam(exam_id: str, db: Session = Depends(get_db)):
    """Start exam"""
    # TODO: Get user_id from request.state.user
    user_id = "placeholder"
    attempt = ExamService.start_exam_attempt(db, user_id, exam_id)
    return attempt


@router.post("/attempts/{attempt_id}/submit", response_model=dict)
async def submit_answer(attempt_id: str, data: ResponseCreate, db: Session = Depends(get_db)):
    """Submit answer"""
    ExamService.submit_answer(db, attempt_id, data.question_id, data.answer)
    return {"detail": "Answer submitted"}


@router.post("/attempts/{attempt_id}/complete", response_model=ExamAttemptResponse)
async def complete_exam(attempt_id: str, db: Session = Depends(get_db)):
    """Complete exam"""
    attempt = ExamService.complete_exam(db, attempt_id)
    return attempt
