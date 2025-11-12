"""
Add sample news articles to the database for testing.
"""
import sys
import os
from datetime import datetime, timedelta

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.db.database import SessionLocal, engine, Base
from app.db.models import Article, Category
import uuid

# Create tables if they don't exist
Base.metadata.create_all(bind=engine)

# Sample articles
sample_articles = [
    {
        "title": "Revolutionary AI Breakthrough: New Model Surpasses Human Performance",
        "content": "Scientists have developed a new artificial intelligence model that has achieved unprecedented results in natural language understanding. The model, trained on vast datasets, demonstrates capabilities that exceed human performance in several benchmark tests. This breakthrough could revolutionize how we interact with technology and solve complex problems.",
        "summary": "A new AI model has achieved breakthrough performance, surpassing human capabilities in language understanding tasks.",
        "url": "https://example.com/ai-breakthrough",
        "image_url": "https://images.unsplash.com/photo-1677442136019-21780ecad995?w=800",
        "source_name": "Tech News Daily",
        "author": "Dr. Sarah Johnson",
        "category_slug": "technology",
        "published_at": datetime.now() - timedelta(hours=2),
    },
    {
        "title": "Global Markets Reach All-Time High Amid Economic Optimism",
        "content": "Stock markets around the world surged to record highs today as investors responded positively to strong economic indicators and optimistic forecasts. Major indices in the US, Europe, and Asia all posted significant gains. Analysts attribute this surge to improved trade relations and robust corporate earnings reports.",
        "summary": "Global stock markets hit record highs as economic optimism drives investor confidence worldwide.",
        "url": "https://example.com/markets-high",
        "image_url": "https://images.unsplash.com/photo-1611974789855-9c2a0a7236a3?w=800",
        "source_name": "Financial Times",
        "author": "Michael Chen",
        "category_slug": "business",
        "published_at": datetime.now() - timedelta(hours=5),
    },
    {
        "title": "Championship Finals: Epic Match Ends in Overtime Victory",
        "content": "In a thrilling championship match that went into triple overtime, the underdog team secured a dramatic victory with a last-second goal. The match, watched by millions worldwide, will go down in history as one of the most exciting finals ever played. Fans celebrated in the streets as their team claimed the championship title.",
        "summary": "An epic championship match ended in triple overtime with a dramatic last-second victory.",
        "url": "https://example.com/championship-final",
        "image_url": "https://images.unsplash.com/photo-1574629810360-7efbbe195018?w=800",
        "source_name": "Sports Central",
        "author": "Alex Rodriguez",
        "category_slug": "sports",
        "published_at": datetime.now() - timedelta(hours=8),
    },
    {
        "title": "New Study Reveals Benefits of Mediterranean Diet",
        "content": "A comprehensive 10-year study has confirmed the significant health benefits of the Mediterranean diet. Researchers found that participants following this diet had lower rates of heart disease, improved cognitive function, and increased longevity. The study tracked over 10,000 participants across multiple countries.",
        "summary": "A 10-year study confirms the Mediterranean diet significantly improves heart health and cognitive function.",
        "url": "https://example.com/mediterranean-diet",
        "image_url": "https://images.unsplash.com/photo-1490645935967-10de6ba17061?w=800",
        "source_name": "Health Today",
        "author": "Dr. Emily Watson",
        "category_slug": "health",
        "published_at": datetime.now() - timedelta(hours=12),
    },
    {
        "title": "Breakthrough Discovery: Scientists Find New Planet in Habitable Zone",
        "content": "Astronomers have discovered a new exoplanet located in the habitable zone of its star system. The planet, located 120 light-years away, has conditions that could potentially support life. This discovery brings the total number of potentially habitable planets to over 50, expanding our understanding of the universe.",
        "summary": "Astronomers discover a new potentially habitable exoplanet 120 light-years away, expanding the search for life.",
        "url": "https://example.com/new-planet",
        "image_url": "https://images.unsplash.com/photo-1446776653964-20c1d3a81b06?w=800",
        "source_name": "Space Explorer",
        "author": "Dr. James Mitchell",
        "category_slug": "science",
        "published_at": datetime.now() - timedelta(days=1),
    },
    {
        "title": "Major Policy Reform Announced: New Legislation Takes Effect",
        "content": "The government has announced a major policy reform that will affect millions of citizens. The new legislation, which takes effect immediately, addresses key issues in healthcare, education, and social welfare. Lawmakers from both parties have expressed support for the comprehensive reform package.",
        "summary": "Government announces major policy reform affecting healthcare, education, and social welfare systems.",
        "url": "https://example.com/policy-reform",
        "image_url": "https://images.unsplash.com/photo-1557804506-669a67965ba0?w=800",
        "source_name": "National News",
        "author": "Robert Thompson",
        "category_slug": "politics",
        "published_at": datetime.now() - timedelta(days=2),
    },
    {
        "title": "Award-Winning Film Breaks Box Office Records",
        "content": "The highly anticipated film has shattered box office records in its opening weekend, grossing over $200 million worldwide. Critics and audiences alike have praised the film for its compelling storytelling and stunning visuals. The success marks a significant milestone for the film industry.",
        "summary": "Award-winning film breaks box office records, grossing over $200 million in its opening weekend.",
        "url": "https://example.com/box-office-record",
        "image_url": "https://images.unsplash.com/photo-1489599849927-2ee91cede3ba?w=800",
        "source_name": "Entertainment Weekly",
        "author": "Lisa Martinez",
        "category_slug": "entertainment",
        "published_at": datetime.now() - timedelta(days=3),
    },
    {
        "title": "Tech Giant Announces Revolutionary Smartphone with AI Features",
        "content": "A leading technology company has unveiled its latest smartphone featuring advanced AI capabilities. The device includes real-time language translation, enhanced photography with AI assistance, and intelligent battery management. Pre-orders have already exceeded expectations, with millions of units reserved.",
        "summary": "New smartphone with advanced AI features announced, including real-time translation and AI-enhanced photography.",
        "url": "https://example.com/ai-smartphone",
        "image_url": "https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=800",
        "source_name": "Tech Review",
        "author": "David Kim",
        "category_slug": "technology",
        "published_at": datetime.now() - timedelta(hours=1),
    },
    {
        "title": "Renewable Energy Milestone: Solar Power Reaches 50% of Grid",
        "content": "For the first time in history, solar power has supplied over 50% of the national grid's energy needs during peak hours. This milestone represents a significant shift towards renewable energy and demonstrates the viability of solar power as a primary energy source. Experts predict this trend will continue to grow.",
        "summary": "Solar power achieves historic milestone, supplying over 50% of grid energy during peak hours.",
        "url": "https://example.com/solar-milestone",
        "image_url": "https://images.unsplash.com/photo-1509391366360-2e959784a276?w=800",
        "source_name": "Green Energy News",
        "author": "Jennifer Lee",
        "category_slug": "science",
        "published_at": datetime.now() - timedelta(hours=6),
    },
    {
        "title": "International Summit Addresses Climate Change Crisis",
        "content": "World leaders gathered at an international summit to address the urgent climate change crisis. The summit resulted in new commitments to reduce carbon emissions and invest in green technology. Countries pledged to work together to achieve carbon neutrality by 2050, marking a historic agreement.",
        "summary": "International summit results in historic climate commitments, with countries pledging carbon neutrality by 2050.",
        "url": "https://example.com/climate-summit",
        "image_url": "https://images.unsplash.com/photo-1611273426858-450d8e3c9fce?w=800",
        "source_name": "Global News",
        "author": "Maria Garcia",
        "category_slug": "politics",
        "published_at": datetime.now() - timedelta(days=1),
    },
]

def add_sample_articles():
    db = SessionLocal()
    try:
        articles_added = 0
        
        for article_data in sample_articles:
            # Check if article already exists
            existing = db.query(Article).filter(Article.url == article_data["url"]).first()
            if existing:
                print(f"Article already exists: {article_data['title'][:50]}...")
                continue
            
            # Get category
            category = db.query(Category).filter(Category.slug == article_data.pop("category_slug")).first()
            if not category:
                # Use general category if not found
                category = db.query(Category).filter(Category.slug == "general").first()
            
            # Create article
            article = Article(
                **article_data,
                category_id=category.id if category else None,
                view_count=0
            )
            
            db.add(article)
            articles_added += 1
            print(f"✅ Added: {article_data['title'][:60]}...")
        
        db.commit()
        print(f"\n🎉 Successfully added {articles_added} sample articles!")
        print(f"Total articles in database: {db.query(Article).count()}")
        
    except Exception as e:
        db.rollback()
        print(f"❌ Error adding sample articles: {e}")
        import traceback
        traceback.print_exc()
    finally:
        db.close()

if __name__ == "__main__":
    print("Adding sample articles to database...\n")
    add_sample_articles()

