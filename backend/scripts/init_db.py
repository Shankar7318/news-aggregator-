"""
Initialize database with default categories.
Run this script after setting up the database.
"""
import sys
import os

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.db.database import SessionLocal, engine, Base
from app.db.models import Category

# Create tables
Base.metadata.create_all(bind=engine)

# Default categories
categories = [
    {"name": "General", "slug": "general", "description": "General news"},
    {"name": "Technology", "slug": "technology", "description": "Technology news"},
    {"name": "Business", "slug": "business", "description": "Business news"},
    {"name": "Sports", "slug": "sports", "description": "Sports news"},
    {"name": "Entertainment", "slug": "entertainment", "description": "Entertainment news"},
    {"name": "Health", "slug": "health", "description": "Health news"},
    {"name": "Science", "slug": "science", "description": "Science news"},
    {"name": "Politics", "slug": "politics", "description": "Political news"},
]

def init_categories():
    db = SessionLocal()
    try:
        for cat_data in categories:
            existing = db.query(Category).filter(Category.slug == cat_data["slug"]).first()
            if not existing:
                category = Category(**cat_data)
                db.add(category)
                print(f"Added category: {cat_data['name']}")
            else:
                print(f"Category already exists: {cat_data['name']}")
        
        db.commit()
        print("\nDatabase initialized successfully!")
    except Exception as e:
        db.rollback()
        print(f"Error initializing database: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    init_categories()

