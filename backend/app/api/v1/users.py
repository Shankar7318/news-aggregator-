from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from pydantic import BaseModel
import uuid
import sys

from app.db.database import get_db
from app.db.models import User, SavedArticle, Article
from app.api.v1.auth import get_current_user_required as get_current_user

router = APIRouter()


class SavedArticleResponse(BaseModel):
    article_id: str
    title: str
    summary: str
    url: str
    image_url: str
    source_name: str
    saved_at: str
    
    class Config:
        from_attributes = True


@router.post("/saved/{article_id}")
async def save_article(
    article_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Save an article."""
    # Check if article exists
    article = db.query(Article).filter(Article.id == article_id).first()
    if not article:
        raise HTTPException(status_code=404, detail="Article not found")
    
    # Check if already saved
    existing = db.query(SavedArticle).filter(
        SavedArticle.user_id == current_user.id,
        SavedArticle.article_id == article_id
    ).first()
    
    if existing:
        raise HTTPException(status_code=400, detail="Article already saved")
    
    # Save article
    saved_article = SavedArticle(
        user_id=current_user.id,
        article_id=article_id
    )
    db.add(saved_article)
    db.commit()
    
    return {"message": "Article saved successfully"}


@router.delete("/saved/{article_id}")
async def unsave_article(
    article_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Unsave an article."""
    saved_article = db.query(SavedArticle).filter(
        SavedArticle.user_id == current_user.id,
        SavedArticle.article_id == article_id
    ).first()
    
    if not saved_article:
        raise HTTPException(status_code=404, detail="Article not saved")
    
    db.delete(saved_article)
    db.commit()
    
    return {"message": "Article unsaved successfully"}


@router.get("/saved", response_model=List[SavedArticleResponse])
async def get_saved_articles(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get user's saved articles."""
    saved_articles = db.query(SavedArticle).filter(
        SavedArticle.user_id == str(current_user.id)
    ).order_by(SavedArticle.saved_at.desc()).all()
    
    result = []
    for saved in saved_articles:
        article = saved.article
        result.append(SavedArticleResponse(
            article_id=str(article.id),
            title=article.title,
            summary=article.summary or "",
            url=article.url,
            image_url=article.image_url or "",
            source_name=article.source_name or "",
            saved_at=saved.saved_at.isoformat()
        ))
    
    return result

