"""Dashboard service"""
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.modules.exams.models import ExamAttempt
from app.modules.users.models import UserProfile


class DashboardService:
    """Dashboard service"""
    
    @staticmethod
    def get_user_dashboard(db: Session, user_id: str):
        """Get user dashboard"""
        # Get user profile
        profile = db.query(UserProfile).filter(UserProfile.user_id == user_id).first()
        
        # Get exam statistics
        attempts = db.query(ExamAttempt).filter(ExamAttempt.user_id == user_id).all()
        
        total_exams = len(attempts)
        passed_exams = len([a for a in attempts if a.passed])
        failed_exams = total_exams - passed_exams
        
        avg_score = 0
        if attempts:
            avg_score = sum([a.score for a in attempts]) / len(attempts)
        
        return {
            "total_points": profile.total_points if profile else 0,
            "exam_statistics": {
                "total_exams_taken": total_exams,
                "exams_passed": passed_exams,
                "exams_failed": failed_exams,
                "average_score": round(avg_score, 2)
            },
            "recent_activities": []  # TODO: Implement recent activities
        }
