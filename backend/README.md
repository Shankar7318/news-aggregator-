# News Aggregator Backend

FastAPI backend for the News Aggregator platform.

## Setup

1. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Create `.env` file (copy from `.env.example`):
```env
DATABASE_URL=postgresql://newsuser:newspass@localhost:5432/newsaggregator
JWT_SECRET_KEY=your-secret-key-here
NEWS_API_KEY=your-newsapi-key-here
```

4. Make sure PostgreSQL is running (via Docker Compose):
```bash
docker-compose up -d postgres
```

5. Initialize database:
```bash
python scripts/init_db.py
```

6. Run the server:
```bash
uvicorn main:app --reload
```

The API will be available at http://localhost:8000
API documentation at http://localhost:8000/docs

## API Endpoints

### Authentication
- `POST /api/v1/auth/register` - Register new user
- `POST /api/v1/auth/login` - Login (OAuth2 form)
- `GET /api/v1/auth/me` - Get current user

### News
- `GET /api/v1/news` - List articles (paginated)
- `GET /api/v1/news/{id}` - Get article by ID
- `GET /api/v1/news/categories/list` - List categories
- `POST /api/v1/news/fetch` - Fetch news from API

### Users
- `GET /api/v1/users/saved` - Get saved articles
- `POST /api/v1/users/saved/{article_id}` - Save article
- `DELETE /api/v1/users/saved/{article_id}` - Unsave article

## Getting News API Key

1. Visit https://newsapi.org/
2. Sign up for free account
3. Get your API key from dashboard
4. Add to `.env` file as `NEWS_API_KEY`

