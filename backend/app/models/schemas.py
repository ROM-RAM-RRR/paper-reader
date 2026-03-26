"""
Pydantic schemas for request and response models
"""
from typing import Optional, List
from pydantic import BaseModel, Field
from datetime import datetime


class SearchRequest(BaseModel):
    """Search request model"""
    query: str = Field(..., description="Search query string")
    max_results: int = Field(default=10, ge=1, le=50, description="Maximum number of results")
    sort_by: str = Field(default="relevance", description="Sort method: relevance, date, citations")
    domains: Optional[List[str]] = Field(default=["cs"], description="Academic domains")


class PaperBase(BaseModel):
    """Base paper model"""
    paper_id: str
    title: str
    authors: List[str]
    date: Optional[str] = None
    abstract: str = ""
    url: str = ""


class Paper(PaperBase):
    """Full paper model with AI-generated content"""
    summary: Optional[str] = None
    innovations: Optional[List[str]] = None
    citations: int = 0


class SearchResponse(BaseModel):
    """Search response model"""
    results: List[Paper]
    total: int
    query: str
    timestamp: datetime = Field(default_factory=datetime.now)


class HistoryItem(BaseModel):
    """History item model"""
    id: int
    query: str
    max_results: int
    sort_by: str
    domains: List[str]
    result_count: int
    timestamp: datetime


class HistoryResponse(BaseModel):
    """History response model"""
    items: List[HistoryItem]
    total: int