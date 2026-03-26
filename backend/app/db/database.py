"""
Database configuration and models
"""
from sqlalchemy import create_engine, Column, Integer, String, DateTime, JSON
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime
import os

Base = declarative_base()


class SearchHistory(Base):
    """Search history database model"""
    __tablename__ = "search_history"

    id = Column(Integer, primary_key=True, autoincrement=True)
    query = Column(String, nullable=False)
    max_results = Column(Integer, default=10)
    sort_by = Column(String, default="relevance")
    domains = Column(JSON, default=list)
    result_count = Column(Integer, default=0)
    timestamp = Column(DateTime, default=datetime.now)


# Database setup (optional - only init if DATABASE_URL is set)
DATABASE_URL = os.getenv("DATABASE_URL")
_engine = None
_SessionLocal = None

if DATABASE_URL:
    _engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
    _SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=_engine)

# Export engine and SessionLocal for conditional use
engine = _engine
SessionLocal = _SessionLocal


def init_db():
    """Initialize database tables"""
    if _engine:
        Base.metadata.create_all(bind=_engine)


def get_db():
    """Get database session"""
    if not _SessionLocal:
        return None
    db = _SessionLocal()
    try:
        yield db
    finally:
        db.close()