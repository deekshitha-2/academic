"""Exam repository"""
from sqlalchemy.orm import Session
from app.modules.exams.models import Exam, Question, ExamAttempt, Response
from typing import Optional, List


class ExamRepository:
    """Exam repository"""
    
    @staticmethod
    def create_exam(db: Session, subject_id: str, title: str, description: str = None, duration_minutes: int = None) -> Exam:
        """Create exam"""
        exam = Exam(subject_id=subject_id, title=title, description=description, duration_minutes=duration_minutes)
        db.add(exam)
        db.commit()
        db.refresh(exam)
        return exam
    
    @staticmethod
    def get_exam(db: Session, exam_id: str) -> Optional[Exam]:
        """Get exam"""
        return db.query(Exam).filter(Exam.id == exam_id).first()
    
    @staticmethod
    def get_all_exams(db: Session) -> List[Exam]:
        """Get all exams"""
        return db.query(Exam).all()


class QuestionRepository:
    """Question repository"""
    
    @staticmethod
    def create_question(db: Session, exam_id: str, question_text: str, correct_answer: str, **kwargs) -> Question:
        """Create question"""
        question = Question(exam_id=exam_id, question_text=question_text, correct_answer=correct_answer, **kwargs)
        db.add(question)
        db.commit()
        db.refresh(question)
        return question
    
    @staticmethod
    def get_exam_questions(db: Session, exam_id: str) -> List[Question]:
        """Get exam questions"""
        return db.query(Question).filter(Question.exam_id == exam_id).all()


class ExamAttemptRepository:
    """Exam attempt repository"""
    
    @staticmethod
    def create_attempt(db: Session, user_id: str, exam_id: str) -> ExamAttempt:
        """Create exam attempt"""
        attempt = ExamAttempt(user_id=user_id, exam_id=exam_id)
        db.add(attempt)
        db.commit()
        db.refresh(attempt)
        return attempt
    
    @staticmethod
    def get_attempt(db: Session, attempt_id: str) -> Optional[ExamAttempt]:
        """Get attempt"""
        return db.query(ExamAttempt).filter(ExamAttempt.id == attempt_id).first()


class ResponseRepository:
    """Response repository"""
    
    @staticmethod
    def create_response(db: Session, attempt_id: str, question_id: str, answer: str) -> Response:
        """Create response"""
        response = Response(attempt_id=attempt_id, question_id=question_id, answer=answer)
        db.add(response)
        db.commit()
        db.refresh(response)
        return response
    
    @staticmethod
    def get_attempt_responses(db: Session, attempt_id: str) -> List[Response]:
        """Get attempt responses"""
        return db.query(Response).filter(Response.attempt_id == attempt_id).all()
