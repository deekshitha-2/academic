"""Exams and questions models"""
from sqlalchemy import Column, String, Integer, Float, DateTime, ForeignKey, Boolean, Enum as SqlEnum
from sqlalchemy.dialects.postgresql import UUID, JSON
from datetime import datetime
from enum import Enum
import uuid
from app.infrastructure.database import Base


class Exam(Base):
    """Exam model"""
    __tablename__ = "exams"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    subject_id = Column(UUID(as_uuid=True), ForeignKey("subjects.id"), nullable=False)
    title = Column(String(255), nullable=False)
    description = Column(String(1000))
    total_questions = Column(Integer, default=0)
    duration_minutes = Column(Integer)
    passing_score = Column(Float, default=60.0)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class Question(Base):
    """Question model"""
    __tablename__ = "questions"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    exam_id = Column(UUID(as_uuid=True), ForeignKey("exams.id"), nullable=False)
    question_text = Column(String(2000), nullable=False)
    question_type = Column(String(50), default="multiple_choice")  # multiple_choice, true_false, short_answer
    options = Column(JSON)  # For multiple choice: {"A": "option1", "B": "option2", ...}
    correct_answer = Column(String(500), nullable=False)
    marks = Column(Integer, default=1)
    created_at = Column(DateTime, default=datetime.utcnow)


class ExamAttempt(Base):
    """Exam attempt model"""
    __tablename__ = "exam_attempts"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    exam_id = Column(UUID(as_uuid=True), ForeignKey("exams.id"), nullable=False)
    score = Column(Float, default=0.0)
    passed = Column(Boolean, default=False)
    started_at = Column(DateTime, default=datetime.utcnow)
    completed_at = Column(DateTime)
    created_at = Column(DateTime, default=datetime.utcnow)


class Response(Base):
    """Question response model"""
    __tablename__ = "responses"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    attempt_id = Column(UUID(as_uuid=True), ForeignKey("exam_attempts.id"), nullable=False)
    question_id = Column(UUID(as_uuid=True), ForeignKey("questions.id"), nullable=False)
    answer = Column(String(500))
    is_correct = Column(Boolean, default=False)
    marks_obtained = Column(Float, default=0.0)
    created_at = Column(DateTime, default=datetime.utcnow)
