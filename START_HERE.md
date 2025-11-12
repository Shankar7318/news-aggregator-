# 🚀 Quick Start Guide

Follow these steps to get your News Aggregator up and running!

## Prerequisites

- Node.js 18+ installed
- Python 3.11+ installed
- Docker Desktop installed (for databases)

## Step 1: Start Infrastructure Services

Open a terminal and run:

```bash
docker-compose up -d
```

This starts:
- PostgreSQL (port 5432)
- MongoDB (port 27017)
- Redis (port 6379)
- Elasticsearch (port 9200)
- RabbitMQ (port 5672)

Wait a minute for services to start, then verify:
```bash
docker-compose ps
```

## Step 2: Set Up Backend

1. Navigate to backend directory:
```bash
cd backend
```

2. Create virtual environment:
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create `.env` file in `backend/` directory:
```env
DATABASE_URL=postgresql://newsuser:newspass@localhost:5432/newsaggregator
REDIS_URL=redis://localhost:6379
JWT_SECRET_KEY=dev-secret-key-change-in-production
JWT_ALGORITHM=HS256
JWT_ACCESS_TOKEN_EXPIRE_MINUTES=1440
JWT_REFRESH_TOKEN_EXPIRE_DAYS=7
NEWS_API_KEY=your-newsapi-key-here
NEWS_API_BASE_URL=https://newsapi.org/v2
CORS_ORIGINS=["http://localhost:3000","http://localhost:3001"]
```

5. Initialize database:
```bash
python scripts/init_db.py
```

6. Start backend server:
```bash
uvicorn main:app --reload
```

Backend will run at http://localhost:8000
API docs at http://localhost:8000/docs

## Step 3: Set Up Frontend

1. Open a NEW terminal and navigate to frontend:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Create `.env.local` file in `frontend/` directory:
```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

4. Start frontend server:
```bash
npm run dev
```

Frontend will run at http://localhost:3000

## Step 4: Get News API Key

1. Visit https://newsapi.org/
2. Sign up for a free account
3. Get your API key from the dashboard
4. Add it to `backend/.env` as `NEWS_API_KEY`

## Step 5: Fetch News

Once you have your News API key:

1. Go to http://localhost:8000/docs
2. Find the `POST /api/v1/news/fetch` endpoint
3. Click "Try it out" and then "Execute"
4. This will fetch articles from NewsAPI

Or use curl:
```bash
curl -X POST http://localhost:8000/api/v1/news/fetch
```

## Step 6: Test the Application

1. Open http://localhost:3000 in your browser
2. You should see the homepage
3. Register a new account
4. Login
5. Browse articles, search, filter by category
6. Save articles to your collection

## Features Available

✅ **Homepage** - Browse articles with pagination
✅ **Search** - Search articles by title/content
✅ **Categories** - Filter by category
✅ **Article Details** - View full article with summary
✅ **Authentication** - Register, login, logout
✅ **Save Articles** - Save articles for later (requires login)
✅ **Dark Mode** - Toggle between light/dark themes
✅ **Responsive Design** - Works on mobile, tablet, desktop

## Troubleshooting

### Backend won't start
- Check if PostgreSQL is running: `docker-compose ps`
- Verify `.env` file exists and has correct values
- Check if port 8000 is available

### Frontend won't start
- Make sure you ran `npm install`
- Check if port 3000 is available
- Verify `.env.local` file exists

### No articles showing
- Make sure you've fetched news using the `/api/v1/news/fetch` endpoint
- Check if News API key is set correctly
- Verify backend is running

### Database connection errors
- Make sure Docker containers are running: `docker-compose ps`
- Check database credentials in `.env` match `docker-compose.yml`

## Next Steps

- Read [PROJECT_OUTLINE.md](./PROJECT_OUTLINE.md) for full feature list
- Follow [IMPLEMENTATION_ROADMAP.md](./IMPLEMENTATION_ROADMAP.md) for advanced features
- Check [SETUP_GUIDE.md](./SETUP_GUIDE.md) for detailed setup instructions

## Project Structure

```
news-aggregator/
├── backend/          # FastAPI backend
│   ├── app/         # Application code
│   ├── scripts/     # Utility scripts
│   └── main.py      # Entry point
├── frontend/        # Next.js frontend
│   ├── app/         # Pages
│   ├── components/  # React components
│   └── lib/         # Utilities
└── docker-compose.yml  # Infrastructure
```

## Need Help?

- Check the documentation files
- Review error messages in terminal
- Verify all services are running
- Make sure environment variables are set

---

**Happy coding! 🎉**

