"""Career service"""
from sqlalchemy.orm import Session
from app.modules.career.models import CareerScore
from typing import Optional


class CareerService:
    """Career readiness service"""
    
    @staticmethod
    def get_or_create_career_score(db: Session, user_id: str) -> CareerScore:
        """Get or create career score"""
        score = db.query(CareerScore).filter(CareerScore.user_id == user_id).first()
        if not score:
            score = CareerScore(user_id=user_id)
            db.add(score)
            db.commit()
            db.refresh(score)
        return score
    
    @staticmethod
    def calculate_career_score(db: Session, user_id: str) -> CareerScore:
        """Calculate career readiness score based on user activities"""
        score = CareerService.get_or_create_career_score(db, user_id)
        
        # TODO: Implement scoring logic
        # - Based on exam scores
        # - Based on points earned
        # - Based on documents uploaded
        # - Based on module completion
        
        technical_score = 0  # Calculate from relevant exams
        soft_skills_score = 0  # Calculate from soft skills assessment
        domain_knowledge_score = 0  # Calculate from domain exams
        
        overall_score = (technical_score + soft_skills_score + domain_knowledge_score) / 3 if any([technical_score, soft_skills_score, domain_knowledge_score]) else 0
        
        score.technical_score = technical_score
        score.soft_skills_score = soft_skills_score
        score.domain_knowledge_score = domain_knowledge_score
        score.overall_score = overall_score
        
        db.commit()
        db.refresh(score)
        return score
    
    @staticmethod
    def get_career_score(db: Session, user_id: str) -> Optional[CareerScore]:
        """Get user career score"""
        return CareerService.get_or_create_career_score(db, user_id)
