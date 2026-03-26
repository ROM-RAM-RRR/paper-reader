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


# Database setup
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./paper_rag.db")
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def init_db():
    """Initialize database tables"""
    Base.metadata.create_all(bind=engine)


def get_db():
    """Get database session"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()