from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import desc, or_
from typing import Optional, List
from pydantic import BaseModel
from datetime import datetime
import httpx

from app.db.database import get_db
from app.db.models import Article, Category, SavedArticle, User
from app.api.v1.auth import get_current_user
from app.core.config import settings

router = APIRouter()


class ArticleResponse(BaseModel):
    id: str
    title: str
    content: Optional[str]
    summary: Optional[str]
    url: str
    image_url: Optional[str]
    source_name: Optional[str]
    author: Optional[str]
    published_at: Optional[datetime]
    category: Optional[str]
    sentiment_label: Optional[str]
    view_count: int
    is_saved: bool = False
    
    class Config:
        from_attributes = True


class ArticleListResponse(BaseModel):
    articles: List[ArticleResponse]
    total: int
    page: int
    page_size: int
    total_pages: int


@router.get("/", response_model=ArticleListResponse)
async def get_articles(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    category: Optional[str] = None,
    search: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: Optional[User] = Depends(get_current_user)
):
    """Get paginated list of articles (anonymous access allowed)."""
    query = db.query(Article)
    
    # Filter by category
    if category:
        category_obj = db.query(Category).filter(Category.slug == category).first()
        if category_obj:
            query = query.filter(Article.category_id == category_obj.id)
    
    # Search in title and content
    if search:
        search_term = f"%{search}%"
        query = query.filter(
            or_(
                Article.title.ilike(search_term),
                Article.content.ilike(search_term)
            )
        )
    
    # Get total count
    total = query.count()
    
    # Pagination
    articles = query.order_by(desc(Article.published_at)).offset((page - 1) * page_size).limit(page_size).all()
    
    # Check if articles are saved (if user is authenticated)
    saved_article_ids = set()
    if current_user:
        saved = db.query(SavedArticle).filter(SavedArticle.user_id == current_user.id).all()
        saved_article_ids = {s.article_id for s in saved}
    
    # Format response
    article_list = []
    for article in articles:
        article_dict = {
            "id": str(article.id),
            "title": article.title,
            "content": article.content,
            "summary": article.summary,
            "url": article.url,
            "image_url": article.image_url,
            "source_name": article.source_name,
            "author": article.author,
            "published_at": article.published_at,
            "category": article.category.slug if article.category else None,
            "sentiment_label": article.sentiment_label,
            "view_count": article.view_count,
            "is_saved": article.id in saved_article_ids
        }
        article_list.append(ArticleResponse(**article_dict))
    
    total_pages = (total + page_size - 1) // page_size
    
    return {
        "articles": article_list,
        "total": total,
        "page": page,
        "page_size": page_size,
        "total_pages": total_pages
    }


@router.get("/{article_id}", response_model=ArticleResponse)
async def get_article(
    article_id: str,
    db: Session = Depends(get_db),
    current_user: Optional[User] = Depends(get_current_user)
):
    """Get article by ID."""
    article = db.query(Article).filter(Article.id == article_id).first()
    if not article:
        raise HTTPException(status_code=404, detail="Article not found")
    
    # Increment view count
    article.view_count += 1
    db.commit()
    
    # Check if saved
    is_saved = False
    if current_user:
        saved = db.query(SavedArticle).filter(
            SavedArticle.user_id == current_user.id,
            SavedArticle.article_id == article_id
        ).first()
        is_saved = saved is not None
    
    return ArticleResponse(
        id=str(article.id),
        title=article.title,
        content=article.content,
        summary=article.summary,
        url=article.url,
        image_url=article.image_url,
        source_name=article.source_name,
        author=article.author,
        published_at=article.published_at,
        category=article.category.slug if article.category else None,
        sentiment_label=article.sentiment_label,
        view_count=article.view_count,
        is_saved=is_saved
    )


@router.get("/categories/list")
async def get_categories(db: Session = Depends(get_db)):
    """Get all categories."""
    categories = db.query(Category).all()
    return [{"id": str(c.id), "name": c.name, "slug": c.slug} for c in categories]


@router.post("/fetch")
async def fetch_news(db: Session = Depends(get_db)):
    """Fetch news from external API."""
    if not settings.NEWS_API_KEY:
        raise HTTPException(status_code=500, detail="News API key not configured")
    
    try:
        async with httpx.AsyncClient() as client:
            # Fetch top headlines
            response = await client.get(
                f"{settings.NEWS_API_BASE_URL}/top-headlines",
                params={
                    "apiKey": settings.NEWS_API_KEY,
                    "country": "us",
                    "pageSize": 50
                },
                timeout=30.0
            )
            response.raise_for_status()
            data = response.json()
            
            articles_added = 0
            for item in data.get("articles", []):
                # Check if article already exists
                existing = db.query(Article).filter(Article.url == item.get("url")).first()
                if existing:
                    continue
                
                # Get or create category
                category = None
                # For now, we'll use a default category or create one
                default_category = db.query(Category).filter(Category.slug == "general").first()
                if not default_category:
                    default_category = Category(name="General", slug="general")
                    db.add(default_category)
                    db.commit()
                category = default_category
                
                # Parse published date
                published_at = None
                if item.get("publishedAt"):
                    try:
                        published_at = datetime.fromisoformat(item["publishedAt"].replace("Z", "+00:00"))
                    except:
                        pass
                
                # Create article
                article = Article(
                    title=item.get("title", ""),
                    content=item.get("content", ""),
                    url=item.get("url", ""),
                    image_url=item.get("urlToImage"),
                    source_name=item.get("source", {}).get("name"),
                    author=item.get("author"),
                    published_at=published_at,
                    category_id=category.id
                )
                
                db.add(article)
                articles_added += 1
            
            db.commit()
            
            return {
                "message": f"Fetched {articles_added} new articles",
                "articles_added": articles_added
            }
    
    except httpx.HTTPError as e:
        raise HTTPException(status_code=500, detail=f"Error fetching news: {str(e)}")

