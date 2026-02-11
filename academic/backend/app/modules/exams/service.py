"""Exam service"""
from sqlalchemy.orm import Session
from app.modules.exams.repository import ExamRepository, QuestionRepository, ExamAttemptRepository, ResponseRepository
from datetime import datetime


class ExamService:
    """Exam service"""
    
    @staticmethod
    def create_exam(db: Session, subject_id: str, title: str, description: str = None, duration_minutes: int = None):
        """Create exam"""
        return ExamRepository.create_exam(db, subject_id, title, description, duration_minutes)
    
    @staticmethod
    def get_exam(db: Session, exam_id: str):
        """Get exam"""
        return ExamRepository.get_exam(db, exam_id)
    
    @staticmethod
    def get_all_exams(db: Session):
        """Get all exams"""
        return ExamRepository.get_all_exams(db)
    
    @staticmethod
    def add_question(db: Session, exam_id: str, question_text: str, correct_answer: str, **kwargs):
        """Add question to exam"""
        question = QuestionRepository.create_question(db, exam_id, question_text, correct_answer, **kwargs)
        # Update total_questions count
        exam = ExamRepository.get_exam(db, exam_id)
        exam.total_questions += 1
        db.commit()
        return question
    
    @staticmethod
    def get_exam_questions(db: Session, exam_id: str):
        """Get exam questions"""
        return QuestionRepository.get_exam_questions(db, exam_id)
    
    @staticmethod
    def start_exam_attempt(db: Session, user_id: str, exam_id: str):
        """Start exam attempt"""
        return ExamAttemptRepository.create_attempt(db, user_id, exam_id)
    
    @staticmethod
    def submit_answer(db: Session, attempt_id: str, question_id: str, answer: str):
        """Submit answer"""
        return ResponseRepository.create_response(db, attempt_id, question_id, answer)
    
    @staticmethod
    def complete_exam(db: Session, attempt_id: str):
        """Complete exam and calculate score"""
        attempt = ExamAttemptRepository.get_attempt(db, attempt_id)
        responses = ResponseRepository.get_attempt_responses(db, attempt_id)
        
        total_score = 0
        for response in responses:
            # TODO: Implement score calculation
            total_score += response.marks_obtained
        
        attempt.score = total_score
        attempt.completed_at = datetime.utcnow()
        # TODO: Get passing score from exam
        attempt.passed = total_score >= 60
        db.commit()
        return attempt
