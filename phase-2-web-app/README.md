# Phase 2 Todo App - Full-Stack Web Application

A production-ready, multi-user todo application with authentication, built as Phase II of the PIAIC Hackathon project.

## Overview

This is a full-stack web application that extends the Phase I CLI todo app into a cloud-ready, multi-user system with:

- **Backend**: FastAPI + SQLModel + PostgreSQL
- **Frontend**: Next.js 14 + TypeScript + Tailwind CSS
- **Authentication**: JWT-based with secure password hashing
- **Database**: Neon Serverless PostgreSQL (production) / PostgreSQL (local)
- **Deployment**: Railway/Render (backend) + Vercel (frontend)

## Project Structure

```
phase-2-web-app/
├── backend/              # FastAPI backend application
│   ├── src/
│   │   ├── core/        # Configuration, database, security
│   │   ├── models/      # SQLModel database models
│   │   ├── schemas/     # Pydantic request/response schemas
│   │   ├── services/    # Business logic layer
│   │   ├── api/         # FastAPI route handlers
│   │   └── middleware/  # Auth middleware
│   ├── tests/           # Backend tests (unit, integration, contract)
│   ├── alembic/         # Database migrations
│   └── requirements.txt # Python dependencies
│
├── frontend/            # Next.js frontend application
│   ├── src/
│   │   ├── app/        # Next.js App Router pages
│   │   ├── components/ # React components (ui, auth, todos)
│   │   ├── lib/        # Utilities (api, auth, types)
│   │   ├── hooks/      # Custom React hooks
│   │   └── store/      # Zustand state management
│   ├── tests/          # Frontend tests (components, e2e)
│   └── package.json    # Node.js dependencies
│
└── docker-compose.yml   # Local development environment
```

## Prerequisites

- **Docker & Docker Compose** (recommended for local development)
- **Python 3.11+** (for backend development without Docker)
- **Node.js 20+** (for frontend development)
- **PostgreSQL 15+** (if not using Docker)

## Quick Start

### Option 1: Using Docker Compose (Recommended)

1. **Clone the repository**
   ```bash
   cd phase-2-web-app
   ```

2. **Start all services**
   ```bash
   docker-compose up
   ```

3. **Access the applications**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - API Docs: http://localhost:8000/docs

### Option 2: Manual Setup

#### Backend Setup

1. **Create virtual environment**
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment**
   ```bash
   cp .env.example .env
   # Edit .env with your database credentials
   ```

4. **Run migrations**
   ```bash
   alembic upgrade head
   ```

5. **Start the server**
   ```bash
   uvicorn src.main:app --reload
   ```

#### Frontend Setup

1. **Install dependencies**
   ```bash
   cd frontend
   npm install
   ```

2. **Configure environment**
   ```bash
   cp .env.local.example .env.local
   # Edit .env.local with your API URL
   ```

3. **Start development server**
   ```bash
   npm run dev
   ```

## Development

### Backend Development

- **Run tests**: `pytest`
- **Check coverage**: `pytest --cov`
- **Format code**: `black src tests`
- **Lint code**: `pylint src`
- **Type check**: `mypy src`

See [backend/README.md](backend/README.md) for detailed backend documentation.

### Frontend Development

- **Run tests**: `npm test`
- **Check coverage**: `npm run test:coverage`
- **Run E2E tests**: `npm run e2e`
- **Format code**: `npx prettier --write .`
- **Lint code**: `npm run lint`

See [frontend/README.md](frontend/README.md) for detailed frontend documentation.

## Features

### Phase II MVP (Current)

- ✅ User registration and authentication
- ✅ Secure login/logout with JWT tokens
- ✅ View personal todos
- ✅ Add new todos
- ✅ Mark todos as complete
- ✅ Update todo text
- ✅ Delete todos
- ✅ Filter todos by status
- ✅ Responsive design (mobile-first)

### Future Enhancements

- [ ] Real-time updates (WebSockets)
- [ ] Offline support (PWA)
- [ ] Todo categories and tags
- [ ] Due dates and reminders
- [ ] Sharing and collaboration

## API Documentation

The backend provides automatic interactive API documentation:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Testing

### Backend Tests

```bash
cd backend

# Run all tests
pytest

# Run with coverage
pytest --cov

# Run specific test types
pytest -m unit           # Unit tests only
pytest -m integration    # Integration tests only
pytest -m contract       # Contract tests only
```

### Frontend Tests

```bash
cd frontend

# Run component tests
npm test

# Run E2E tests
npm run e2e

# Run with coverage
npm run test:coverage
```

## Deployment

### Backend (Railway/Render)

1. Connect your GitHub repository
2. Set environment variables:
   - `DATABASE_URL` (Neon PostgreSQL connection string)
   - `JWT_SECRET` (secure random string)
   - `ENVIRONMENT=production`
3. Deploy from `backend/` directory

### Frontend (Vercel)

1. Import the project from GitHub
2. Set build settings:
   - Build command: `npm run build`
   - Output directory: `.next`
3. Set environment variables:
   - `NEXT_PUBLIC_API_URL` (backend API URL)
4. Deploy

## Environment Variables

### Backend (.env)

```bash
DATABASE_URL=postgresql://user:password@localhost:5432/todoapp_dev
JWT_SECRET=your-super-secret-jwt-key-change-in-production
JWT_ALGORITHM=HS256
JWT_EXPIRATION_HOURS=24
ENVIRONMENT=development
CORS_ORIGINS=http://localhost:3000,http://127.0.0.1:3000
```

### Frontend (.env.local)

```bash
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_ENVIRONMENT=development
```

## Architecture

This application follows a layered architecture:

### Backend Layers

1. **API Layer** (`src/api/`): FastAPI route handlers
2. **Service Layer** (`src/services/`): Business logic
3. **Model Layer** (`src/models/`): SQLModel database models
4. **Schema Layer** (`src/schemas/`): Pydantic validation schemas
5. **Core Layer** (`src/core/`): Configuration and utilities

### Frontend Architecture

1. **Pages** (`src/app/`): Next.js App Router pages
2. **Components** (`src/components/`): Reusable UI components
3. **Hooks** (`src/hooks/`): Custom React hooks
4. **Stores** (`src/store/`): Zustand state management
5. **Services** (`src/lib/`): API client and utilities

## Security

- Password hashing with bcrypt (cost factor 12)
- JWT tokens with RS256 algorithm (production)
- CORS configuration for trusted origins
- SQL injection prevention via SQLModel ORM
- XSS protection via React's built-in escaping
- HTTPS required in production

## Performance

- API response time: <200ms (p95)
- Frontend page load: <2s (p95)
- Database query optimization with indexes
- Connection pooling for database
- Static asset caching
- Image optimization with Next.js

## Contributing

1. Follow the existing code style
2. Write tests for new features
3. Ensure all tests pass before committing
4. Update documentation as needed
5. Follow conventional commit messages

## License

MIT License - see LICENSE file for details

## Support

For issues and questions:
- GitHub Issues: [Project Issues](https://github.com/your-repo/issues)
- Documentation: See backend/ and frontend/ README files

---

**Built for PIAIC Hackathon 2024**
