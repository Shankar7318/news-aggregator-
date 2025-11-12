# System Architecture

## Overview

The News Aggregator platform follows a **microservices architecture** with clear separation of concerns, enabling independent scaling and deployment of services.

## Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                         Client Layer                             │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │
│  │   Web App    │  │  Mobile App  │  │  API Clients │          │
│  │  (Next.js)   │  │ (React Nav)  │  │              │          │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘          │
└─────────┼──────────────────┼──────────────────┼──────────────────┘
          │                  │                  │
          └──────────────────┼──────────────────┘
                             │ HTTPS
                    ┌────────▼────────┐
                    │   API Gateway   │
                    │  (Kong/Nginx)   │
                    │  - Rate Limit   │
                    │  - Auth         │
                    │  - Load Balance │
                    └────────┬────────┘
                             │
        ┌────────────────────┼────────────────────┐
        │                    │                    │
┌───────▼────────┐  ┌────────▼────────┐  ┌───────▼────────┐
│  News Service  │  │  User Service  │  │  NLP Service   │
│  (FastAPI)     │  │  (Node.js)     │  │  (Python)      │
│  Port: 8001    │  │  Port: 8002    │  │  Port: 8003    │
└───────┬────────┘  └────────┬────────┘  └───────┬────────┘
        │                    │                    │
        │            ┌────────▼────────┐          │
        │            │  Auth Service   │          │
        │            │  (FastAPI)      │          │
        │            │  Port: 8004     │          │
        │            └─────────────────┘          │
        │                                         │
┌───────▼────────────────────────────────────────▼───────┐
│              Message Queue (RabbitMQ)                  │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐ │
│  │ News Fetcher │  │ NLP Processor│  │ ML Trainer   │ │
│  │  (Celery)    │  │  (Celery)    │  │  (Celery)    │ │
│  └──────────────┘  └──────────────┘  └──────────────┘ │
└─────────────────────────────────────────────────────────┘
        │                    │                    │
┌───────▼────────┐  ┌────────▼────────┐  ┌───────▼────────┐
│  PostgreSQL    │  │  MongoDB        │  │  Elasticsearch │
│  (User Data)   │  │  (Raw Articles) │  │  (Search)      │
│  Port: 5432    │  │  Port: 27017    │  │  Port: 9200    │
└────────────────┘  └────────────────┘  └────────────────┘
        │                    │                    │
        └────────────────────┼────────────────────┘
                             │
                    ┌────────▼────────┐
                    │  Redis Cache    │
                    │  (Sessions/API) │
                    │  Port: 6379     │
                    └─────────────────┘
```

## Service Breakdown

### 1. News Aggregation Service
**Technology**: FastAPI (Python)
**Port**: 8001

**Responsibilities**:
- Fetch news from multiple sources (NewsAPI, GDELT, RSS)
- Store articles in database
- Deduplicate articles
- Manage source configurations
- Rate limiting per source

**Endpoints**:
- `GET /api/v1/news` - List articles
- `GET /api/v1/news/:id` - Get article details
- `GET /api/v1/news/sources` - List sources
- `POST /api/v1/news/fetch` - Trigger manual fetch

**Dependencies**:
- PostgreSQL (article metadata)
- MongoDB (raw content)
- Redis (caching)
- RabbitMQ (task queue)

---

### 2. NLP Processing Service
**Technology**: FastAPI (Python)
**Port**: 8003

**Responsibilities**:
- Text summarization
- Sentiment analysis
- Category classification
- Keyword extraction
- Entity recognition

**Endpoints**:
- `POST /api/v1/nlp/summarize` - Summarize article
- `POST /api/v1/nlp/sentiment` - Analyze sentiment
- `POST /api/v1/nlp/classify` - Classify category
- `POST /api/v1/nlp/keywords` - Extract keywords

**Dependencies**:
- Hugging Face Transformers
- PyTorch models
- Redis (caching results)

---

### 3. Recommendation Service
**Technology**: FastAPI (Python)
**Port**: 8005

**Responsibilities**:
- Generate personalized recommendations
- Track user interactions
- Update recommendation models
- A/B testing

**Endpoints**:
- `GET /api/v1/recommendations` - Get recommendations
- `POST /api/v1/recommendations/feedback` - Submit feedback
- `GET /api/v1/recommendations/explain` - Explain recommendation

**Dependencies**:
- PostgreSQL (user data)
- FAISS/Pinecone (vector DB)
- Redis (caching)

---

### 4. User Management Service
**Technology**: Node.js (Express) or FastAPI
**Port**: 8002

**Responsibilities**:
- User registration/login
- Profile management
- Saved articles
- Reading history
- Preferences

**Endpoints**:
- `POST /api/v1/users/register` - Register
- `POST /api/v1/users/login` - Login
- `GET /api/v1/users/me` - Get profile
- `PUT /api/v1/users/me` - Update profile
- `GET /api/v1/users/me/saved` - Get saved articles

**Dependencies**:
- PostgreSQL (user data)
- Redis (sessions)

---

### 5. Authentication Service
**Technology**: FastAPI (Python)
**Port**: 8004

**Responsibilities**:
- JWT token generation/validation
- OAuth2 integration
- Token refresh
- Session management

**Endpoints**:
- `POST /api/v1/auth/token` - Generate token
- `POST /api/v1/auth/refresh` - Refresh token
- `POST /api/v1/auth/oauth` - OAuth callback

**Dependencies**:
- PostgreSQL (user data)
- Redis (token blacklist)

---

### 6. Search Service
**Technology**: FastAPI (Python)
**Port**: 8006

**Responsibilities**:
- Full-text search
- Semantic search
- Faceted filtering
- Autocomplete

**Endpoints**:
- `GET /api/v1/search` - Search articles
- `GET /api/v1/search/autocomplete` - Autocomplete
- `GET /api/v1/search/suggestions` - Search suggestions

**Dependencies**:
- Elasticsearch
- Vector database (for semantic search)

---

## Data Flow

### Article Processing Flow

```
1. News Fetcher (Celery) → Fetches from APIs
2. News Service → Stores raw article in MongoDB
3. News Service → Stores metadata in PostgreSQL
4. NLP Processor (Celery) → Processes article:
   - Summarization
   - Sentiment analysis
   - Classification
   - Keyword extraction
5. NLP Service → Updates article in PostgreSQL
6. Search Service → Indexes in Elasticsearch
7. Recommendation Service → Updates embeddings
```

### User Request Flow

```
1. User → Frontend → API Gateway
2. API Gateway → Auth Service (validate token)
3. API Gateway → Target Service (News/User/etc.)
4. Service → Database/Cache
5. Service → Response → API Gateway → Frontend
```

## Database Design

### PostgreSQL (Relational Data)

**Tables**:
- `users` - User accounts
- `articles` - Article metadata
- `sources` - News sources
- `categories` - Article categories
- `user_saved_articles` - Saved articles
- `user_reading_history` - Reading history
- `recommendations` - Generated recommendations
- `user_preferences` - User preferences

### MongoDB (Document Store)

**Collections**:
- `raw_articles` - Raw article content
- `processing_logs` - NLP processing logs
- `user_interactions` - User behavior data

### Elasticsearch (Search)

**Indices**:
- `articles` - Searchable article index
- `suggestions` - Autocomplete suggestions

### Redis (Cache)

**Keys**:
- `article:{id}` - Cached article data
- `user:{id}:recommendations` - Cached recommendations
- `session:{token}` - User sessions
- `rate_limit:{ip}` - Rate limiting

## Communication Patterns

### Synchronous (REST)
- User-facing API calls
- Real-time data retrieval
- Low latency requirements

### Asynchronous (Message Queue)
- News fetching
- NLP processing
- Recommendation updates
- Email notifications

### Event-Driven
- Article published → Trigger NLP processing
- User interaction → Update recommendations
- New source added → Start fetching

## Scalability Considerations

### Horizontal Scaling
- Stateless services (can scale horizontally)
- Load balancer distributes traffic
- Database read replicas
- Cache cluster (Redis Cluster)

### Vertical Scaling
- Database optimization
- Model inference optimization (GPU)
- Connection pooling

### Caching Strategy
- **L1 Cache**: In-memory (service level)
- **L2 Cache**: Redis (shared)
- **L3 Cache**: CDN (static assets)

## Security Architecture

### Authentication Flow
```
1. User → Login → Auth Service
2. Auth Service → Validates credentials
3. Auth Service → Generates JWT (access + refresh)
4. Client → Stores tokens
5. Client → Includes token in requests
6. API Gateway → Validates token
```

### Authorization
- Role-based access control (RBAC)
- Resource-level permissions
- API key management

### Data Protection
- Encryption at rest (database)
- Encryption in transit (TLS)
- PII encryption (field-level)

## Monitoring & Observability

### Metrics
- Request rate, latency, error rate
- Database query performance
- Cache hit rates
- Queue lengths

### Logging
- Structured logging (JSON)
- Centralized log aggregation (ELK)
- Log levels (DEBUG, INFO, WARN, ERROR)

### Tracing
- Distributed tracing (Jaeger/Zipkin)
- Request correlation IDs
- Service dependency mapping

## Deployment Architecture

### Development
- Docker Compose
- Local databases
- Single instance services

### Staging
- Kubernetes (minikube/local)
- Separate databases
- CI/CD pipeline

### Production
- Kubernetes (EKS/GKE)
- Managed databases
- Auto-scaling
- Multi-region (future)

## Technology Choices Rationale

### FastAPI (Backend)
- High performance (async)
- Automatic API docs
- Type safety (Pydantic)
- Easy ML integration

### Next.js (Frontend)
- SSR/SSG for SEO
- Built-in optimizations
- Great DX
- Strong ecosystem

### PostgreSQL
- ACID compliance
- Complex queries
- Relational data

### MongoDB
- Flexible schema
- Large documents
- Raw content storage

### Elasticsearch
- Full-text search
- Analytics
- Real-time indexing

### Redis
- Fast caching
- Session storage
- Rate limiting

### RabbitMQ
- Reliable message delivery
- Task queue
- Work distribution

---

**Last Updated**: 2024
**Version**: 1.0.0

