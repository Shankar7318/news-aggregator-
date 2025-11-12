# Setup Guide: AI-Powered News Aggregator

This guide will help you set up the development environment for the News Aggregator project.

## Prerequisites

### Required Software
- **Node.js** 18+ ([Download](https://nodejs.org/))
- **Python** 3.11+ ([Download](https://www.python.org/downloads/))
- **Docker** & **Docker Compose** ([Download](https://www.docker.com/products/docker-desktop))
- **Git** ([Download](https://git-scm.com/downloads))

### Recommended Tools
- **VS Code** with extensions:
  - Python
  - ESLint
  - Prettier
  - Docker
- **Postman** or **Insomnia** (API testing)
- **pgAdmin** or **DBeaver** (Database management)

## Step 1: Clone Repository

```bash
git clone <repository-url>
cd news-aggregator
```

## Step 2: Start Infrastructure Services

Start all required services using Docker Compose:

```bash
docker-compose up -d
```

This will start:
- PostgreSQL (port 5432)
- MongoDB (port 27017)
- Redis (port 6379)
- Elasticsearch (port 9200)
- RabbitMQ (port 5672, Management UI: 15672)

Verify services are running:
```bash
docker-compose ps
```

## Step 3: Backend Setup

### 3.1 Create Virtual Environment

**Windows:**
```bash
cd backend
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
cd backend
python3 -m venv venv
source venv/bin/activate
```

### 3.2 Install Dependencies

```bash
pip install -r requirements.txt
```

### 3.3 Environment Variables

Create `.env` file in `backend/`:

```env
# Database
DATABASE_URL=postgresql://newsuser:newspass@localhost:5432/newsaggregator
MONGODB_URL=mongodb://newsuser:newspass@localhost:27017/newsaggregator?authSource=admin

# Redis
REDIS_URL=redis://localhost:6379

# Elasticsearch
ELASTICSEARCH_URL=http://localhost:9200

# JWT
JWT_SECRET_KEY=your-secret-key-here-change-in-production
JWT_ALGORITHM=HS256
JWT_ACCESS_TOKEN_EXPIRE_MINUTES=15
JWT_REFRESH_TOKEN_EXPIRE_DAYS=7

# News APIs
NEWS_API_KEY=your-newsapi-key-here
GDELT_API_KEY=your-gdelt-key-here

# OAuth (Optional)
GOOGLE_CLIENT_ID=your-google-client-id
GOOGLE_CLIENT_SECRET=your-google-client-secret

# Email (Optional)
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your-email@gmail.com
SMTP_PASSWORD=your-app-password
```

### 3.4 Run Database Migrations

```bash
alembic upgrade head
```

### 3.5 Start Backend Server

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Backend will be available at: http://localhost:8000
API Documentation: http://localhost:8000/docs

## Step 4: Frontend Setup

### 4.1 Install Dependencies

```bash
cd frontend
npm install
```

### 4.2 Environment Variables

Create `.env.local` file in `frontend/`:

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_APP_NAME=News Aggregator
```

### 4.3 Start Development Server

```bash
npm run dev
```

Frontend will be available at: http://localhost:3000

## Step 5: Verify Installation

### 5.1 Check Backend Health

```bash
curl http://localhost:8000/health
```

Expected response:
```json
{"status": "healthy", "timestamp": "2024-01-01T00:00:00Z"}
```

### 5.2 Check Frontend

Open http://localhost:3000 in your browser. You should see the homepage.

### 5.3 Check Database Connections

**PostgreSQL:**
```bash
psql -h localhost -U newsuser -d newsaggregator
```

**MongoDB:**
```bash
mongosh mongodb://newsuser:newspass@localhost:27017/newsaggregator?authSource=admin
```

**Redis:**
```bash
redis-cli -h localhost ping
```

**Elasticsearch:**
```bash
curl http://localhost:9200/_cluster/health
```

## Step 6: Initial Data Setup

### 6.1 Create Admin User (Optional)

```bash
python backend/scripts/create_admin.py
```

### 6.2 Seed Categories

```bash
python backend/scripts/seed_categories.py
```

### 6.3 Fetch Initial News

```bash
python backend/scripts/fetch_news.py
```

## Troubleshooting

### Port Already in Use

If a port is already in use:

1. **Find the process:**
   ```bash
   # Windows
   netstat -ano | findstr :8000
   
   # macOS/Linux
   lsof -i :8000
   ```

2. **Kill the process** or change the port in configuration

### Docker Issues

**Reset Docker containers:**
```bash
docker-compose down -v
docker-compose up -d
```

**View logs:**
```bash
docker-compose logs -f [service-name]
```

### Database Connection Issues

1. Verify services are running: `docker-compose ps`
2. Check connection strings in `.env`
3. Verify credentials match `docker-compose.yml`

### Python Virtual Environment Issues

**Recreate virtual environment:**
```bash
deactivate
rm -rf venv
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
```

### Node.js Issues

**Clear cache and reinstall:**
```bash
rm -rf node_modules package-lock.json
npm cache clean --force
npm install
```

## Development Workflow

### Running Tests

**Backend:**
```bash
cd backend
pytest
```

**Frontend:**
```bash
cd frontend
npm test
```

### Code Formatting

**Backend:**
```bash
black .
isort .
```

**Frontend:**
```bash
npm run lint
npm run format
```

### Database Migrations

**Create migration:**
```bash
alembic revision --autogenerate -m "description"
```

**Apply migrations:**
```bash
alembic upgrade head
```

## Next Steps

1. Read [PROJECT_OUTLINE.md](./PROJECT_OUTLINE.md) for project overview
2. Check [IMPLEMENTATION_ROADMAP.md](./IMPLEMENTATION_ROADMAP.md) for development phases
3. Review [TECHNICAL_SPECIFICATION.md](./TECHNICAL_SPECIFICATION.md) for technical details

## Getting API Keys

### NewsAPI
1. Visit https://newsapi.org/
2. Sign up for free account
3. Get API key from dashboard

### GDELT (Optional)
1. Visit https://www.gdeltproject.org/
2. No API key required for basic usage

### OpenAI (For Advanced Features)
1. Visit https://platform.openai.com/
2. Create account and get API key

## Support

If you encounter issues:
1. Check the troubleshooting section above
2. Review logs: `docker-compose logs`
3. Open an issue on GitHub
4. Check documentation in `docs/` folder

---

**Happy Coding! 🚀**

