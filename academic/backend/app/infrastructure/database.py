"""
SQLAlchemy setup and connection pooling
"""
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from app.core.config import settings

# Create engine with connection pooling
engine = create_engine(
    settings.DATABASE_URL,
    pool_size=settings.DATABASE_POOL_SIZE,
    max_overflow=10,
    echo=settings.DATABASE_ECHO,
    pool_pre_ping=True  # Test connections before using
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for models
Base = declarative_base()


def get_db():
    """Get database session"""
    db = SessionLocal()
    return db


def init_db():
    """Initialize database - create all tables"""
    Base.metadata.create_all(bind=engine)


def close_db():
    """Close database connection"""
    engine.dispose()
