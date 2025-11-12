# Quick Start Guide

Get up and running in 5 minutes!

## Prerequisites Check

```bash
# Check Node.js
node --version  # Should be 18+

# Check Python
python --version  # Should be 3.11+

# Check Docker
docker --version
docker-compose --version
```

## 1. Start Infrastructure (2 minutes)

```bash
docker-compose up -d
```

Wait for services to be healthy:
```bash
docker-compose ps
```

## 2. Backend Setup (1 minute)

```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate

pip install -r requirements.txt
```

Create `.env` file (copy from `.env.example` if available):
```env
DATABASE_URL=postgresql://newsuser:newspass@localhost:5432/newsaggregator
REDIS_URL=redis://localhost:6379
JWT_SECRET_KEY=dev-secret-key-change-in-production
```

Start backend:
```bash
uvicorn main:app --reload
```

## 3. Frontend Setup (1 minute)

```bash
cd frontend
npm install
```

Create `.env.local`:
```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

Start frontend:
```bash
npm run dev
```

## 4. Verify (1 minute)

- Frontend: http://localhost:3000
- API: http://localhost:8000
- API Docs: http://localhost:8000/docs

## Common Commands

### Backend
```bash
# Run tests
pytest

# Format code
black .
isort .

# Database migrations
alembic upgrade head
```

### Frontend
```bash
# Run tests
npm test

# Build
npm run build

# Lint
npm run lint
```

### Docker
```bash
# View logs
docker-compose logs -f

# Stop services
docker-compose down

# Reset everything
docker-compose down -v
```

## Next Steps

1. Read [PROJECT_OUTLINE.md](./PROJECT_OUTLINE.md)
2. Follow [IMPLEMENTATION_ROADMAP.md](./IMPLEMENTATION_ROADMAP.md)
3. Check [SETUP_GUIDE.md](./SETUP_GUIDE.md) for detailed setup

## Troubleshooting

**Port in use?**
- Change port in config or kill process using the port

**Docker issues?**
```bash
docker-compose down -v
docker-compose up -d
```

**Database connection error?**
- Verify services are running: `docker-compose ps`
- Check `.env` file matches `docker-compose.yml`

**Need help?**
- Check [SETUP_GUIDE.md](./SETUP_GUIDE.md) troubleshooting section
- Open an issue on GitHub

---

**Happy coding! 🚀**

