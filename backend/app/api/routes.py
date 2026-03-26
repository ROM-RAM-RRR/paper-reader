"""
API routes for paper search and history
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import Optional
from datetime import datetime

from app.models.schemas import (
    SearchRequest,
    SearchResponse,
    Paper,
    HistoryResponse,
    HistoryItem
)
from app.db.database import get_db, init_db, SearchHistory, SessionLocal
from app.services.search import search_service
from app.services.summary import summary_service

router = APIRouter()


@router.on_event("startup")
async def startup_event():
    """Initialize database on startup"""
    if SessionLocal:
        init_db()


@router.post("/search", response_model=SearchResponse)
async def search_papers(request: SearchRequest, db: Optional[Session] = Depends(get_db)):
    """
    Search for academic papers based on query and filters
    """
    # Search papers from external APIs
    papers = await search_service.search(
        query=request.query,
        max_results=request.max_results,
        sort_by=request.sort_by,
        domains=request.domains
    )

    # Generate AI summaries
    papers = await summary_service.batch_generate(papers)

    # Save to history (only if database is configured)
    if db:
        history = SearchHistory(
            query=request.query,
            max_results=request.max_results,
            sort_by=request.sort_by,
            domains=request.domains,
            result_count=len(papers),
            timestamp=datetime.now()
        )
        db.add(history)
        db.commit()

    return SearchResponse(
        results=papers,
        total=len(papers),
        query=request.query
    )


@router.get("/history", response_model=HistoryResponse)
async def get_history(skip: int = 0, limit: int = 20, db: Optional[Session] = Depends(get_db)):
    """
    Get search history
    """
    if not db:
        return HistoryResponse(items=[], total=0)

    total = db.query(SearchHistory).count()
    items = db.query(SearchHistory).order_by(
        SearchHistory.timestamp.desc()
    ).offset(skip).limit(limit).all()

    history_items = [
        HistoryItem(
            id=item.id,
            query=item.query,
            max_results=item.max_results,
            sort_by=item.sort_by,
            domains=item.domains or [],
            result_count=item.result_count,
            timestamp=item.timestamp
        )
        for item in items
    ]

    return HistoryResponse(items=history_items, total=total)


@router.delete("/history/{history_id}")
async def delete_history(history_id: int, db: Optional[Session] = Depends(get_db)):
    """
    Delete a search history entry
    """
    if not db:
        raise HTTPException(status_code=503, detail="Database not configured")

    item = db.query(SearchHistory).filter(SearchHistory.id == history_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="History item not found")

    db.delete(item)
    db.commit()

    return {"message": "History item deleted", "id": history_id}


@router.get("/paper/{paper_id}")
async def get_paper(paper_id: str):
    """
    Get detailed paper information
    """
    # For now, we don't store papers in DB, just return a placeholder
    # In a full implementation, we might cache papers in DB
    return {"paper_id": paper_id, "message": "Paper details endpoint"}


@router.get("/health")
async def health_check():
    """
    Health check endpoint
    """
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "services": {
            "search": "enabled",
            "summary": "enabled" if summary_service.enabled else "disabled",
            "database": "enabled" if SessionLocal else "disabled"
        }
    }