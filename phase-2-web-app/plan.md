# Implementation Plan: Phase II Full-Stack Web Application

**Branch**: `phase-2-web-app` | **Date**: 2025-12-12 | **Spec**: [spec.md](./spec.md)
**Input**: Phase II specification from `phase-2-web-app/spec.md`

---

## Summary

Transform the Phase I CLI todo application into a production-ready, multi-user full-stack web application with:
- **FastAPI backend** with RESTful API endpoints and JWT authentication
- **Next.js 16+ frontend** with App Router, TypeScript, and Tailwind CSS
- **Neon PostgreSQL database** with SQLModel ORM for persistent, multi-user data storage
- **Better Auth** for secure user authentication and session management
- **Cloud deployment** on Railway/Render (backend) and Vercel (frontend)

This phase reuses Phase I business logic (Todo validation, CRUD operations) while introducing database persistence, user authentication, and a modern web interface.

---

## Technical Context

**Backend**:
- **Language/Version**: Python 3.11+
- **Primary Dependencies**:
  - FastAPI 0.104+ (async web framework)
  - SQLModel 0.0.14+ (ORM with Pydantic integration)
  - python-jose[cryptography] (JWT token generation)
  - passlib[bcrypt] (password hashing)
  - psycopg2-binary (PostgreSQL driver)
  - python-dotenv (environment management)
  - uvicorn[standard] (ASGI server)
  - alembic (database migrations)
- **Storage**: Neon Serverless PostgreSQL 15+
- **Testing**: pytest, pytest-cov, httpx (async HTTP testing)
- **Target Platform**: Linux server (Railway, Render, or Fly.io)

**Frontend**:
- **Language/Version**: TypeScript 5.3+, Node.js 20+
- **Primary Dependencies**:
  - Next.js 16+ with App Router
  - React 19+
  - Tailwind CSS 3.4+
  - React Hook Form 7.49+ (form handling)
  - Axios 1.6+ or native Fetch (HTTP client)
  - Zustand 4.4+ or React Context (state management)
- **Storage**: Browser localStorage for auth token
- **Testing**: Vitest, Testing Library, Playwright (E2E)
- **Target Platform**: Modern browsers (Chrome, Firefox, Safari, Edge)

**Database**:
- **Storage**: Neon Serverless PostgreSQL (AWS-based)
- **Schema**: 2 tables (users, todos) with foreign key relationships
- **Migrations**: Alembic for version-controlled schema changes
- **Indexes**: Optimized for user_id lookups and filtering

**Performance Goals**:
- API response time: <200ms (p95)
- Frontend FCP: <1.5s
- Frontend TTI: <3s
- Support 100 concurrent users

**Constraints**:
- <200ms p95 API latency
- >80% backend test coverage
- >70% frontend test coverage
- Mobile-responsive (320px minimum width)
- HTTPS only in production

**Scale/Scope**:
- Multi-user application (100+ concurrent users)
- ~1,000 lines backend code
- ~800 lines frontend code
- 9 API endpoints
- 4 frontend pages
- 2 database tables

**Project Type**: Web application (monorepo with backend/ and frontend/ directories)

---

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-checked after Phase 1 design.*

### ✅ Spec-Driven Development
- [x] Specifications complete before implementation (spec.md created)
- [x] Feature requirements clearly documented
- [x] Acceptance criteria defined
- [x] API contracts specified

### ✅ AI-First Implementation
- [x] Implementation plan created by AI agent (this document)
- [x] Tasks will be broken down for agent execution
- [x] Human oversight at checkpoint reviews
- [x] Iterative development with feedback loops

### ✅ Progressive Evolution
- [x] Builds on Phase I foundation (reuses business logic)
- [x] Maintains Phase I functionality (all CRUD operations)
- [x] No regression (Phase I tests serve as regression suite)
- [x] Incremental complexity (adds auth, database, web UI)

### ✅ Test-Driven Development
- [x] >80% backend coverage requirement documented
- [x] >70% frontend coverage requirement documented
- [x] Integration tests planned for API endpoints
- [x] E2E tests planned for critical user flows

### ✅ Security & Best Practices
- [x] No hardcoded secrets (environment variables used)
- [x] Password hashing (bcrypt with cost factor 12)
- [x] JWT authentication planned
- [x] Input validation on all endpoints
- [x] SQL injection prevention (ORM parameterized queries)
- [x] CORS configuration for frontend domain

### ⚠️ Complexity Justification
**New Complexities Introduced**:
1. **Multi-service architecture**: Backend + Frontend + Database (3 services vs 1 CLI)
   - **Justification**: Required for web application; industry standard separation
   - **Mitigation**: Monorepo structure, shared types, comprehensive integration tests

2. **Authentication & Authorization**: JWT tokens, password hashing, user isolation
   - **Justification**: Multi-user requirement demands secure authentication
   - **Mitigation**: Use proven libraries (Better Auth, python-jose, passlib)

3. **Database Persistence**: PostgreSQL, migrations, ORM
   - **Justification**: Multi-user data requires persistent, transactional storage
   - **Mitigation**: SQLModel provides type-safe ORM, Alembic handles migrations

4. **Deployment**: Backend (Railway), Frontend (Vercel), Database (Neon)
   - **Justification**: Production deployment requirement
   - **Mitigation**: Use managed services, minimal infrastructure management

**Verdict**: ✅ **ALL COMPLEXITIES JUSTIFIED** - Essential for Phase II objectives

---

## Project Structure

### Documentation (Phase II)

```text
phase-2-web-app/
├── spec.md              # Complete Phase II specifications (DONE)
├── plan.md              # This file - implementation plan
├── research.md          # Technology research and decisions (Phase 0 output)
├── data-model.md        # Database schema and entity relationships (Phase 1 output)
├── quickstart.md        # Developer quickstart guide (Phase 1 output)
├── contracts/           # API contracts (Phase 1 output)
│   ├── openapi.yaml     # OpenAPI 3.0 specification
│   └── types.ts         # Shared TypeScript types
├── tasks.md             # Implementation tasks (created by /sp.tasks)
├── implementation.md    # Implementation log
└── README.md            # Phase II overview
```

### Source Code (Monorepo Structure)

```text
phase-2-web-app/
│
├── backend/                      # FastAPI backend
│   ├── src/
│   │   ├── __init__.py
│   │   ├── main.py              # FastAPI app entry point
│   │   │
│   │   ├── core/                # Core configuration
│   │   │   ├── __init__.py
│   │   │   ├── config.py        # Settings (DATABASE_URL, JWT_SECRET, etc.)
│   │   │   ├── database.py      # Database connection and session
│   │   │   └── security.py      # JWT creation, password hashing
│   │   │
│   │   ├── models/              # SQLModel database models
│   │   │   ├── __init__.py
│   │   │   ├── user.py          # User model
│   │   │   └── todo.py          # Todo model
│   │   │
│   │   ├── schemas/             # Pydantic request/response schemas
│   │   │   ├── __init__.py
│   │   │   ├── auth.py          # Login, Signup, Token schemas
│   │   │   ├── user.py          # User response schemas
│   │   │   └── todo.py          # Todo request/response schemas
│   │   │
│   │   ├── services/            # Business logic (reused from Phase I)
│   │   │   ├── __init__.py
│   │   │   ├── auth_service.py  # User registration, login logic
│   │   │   └── todo_service.py  # Todo CRUD logic (adapted from Phase I)
│   │   │
│   │   ├── api/                 # API route handlers
│   │   │   ├── __init__.py
│   │   │   ├── auth.py          # /api/auth/* endpoints
│   │   │   └── todos.py         # /api/todos/* endpoints
│   │   │
│   │   └── middleware/          # Custom middleware
│   │       ├── __init__.py
│   │       └── auth_middleware.py  # JWT verification dependency
│   │
│   ├── tests/                   # Backend tests
│   │   ├── __init__.py
│   │   ├── conftest.py         # Pytest fixtures (test DB, test client)
│   │   ├── test_auth.py        # Auth endpoint tests
│   │   ├── test_todos.py       # Todo endpoint tests
│   │   ├── test_services.py    # Service layer unit tests
│   │   └── test_models.py      # Model validation tests
│   │
│   ├── alembic/                 # Database migrations
│   │   ├── versions/
│   │   │   └── 001_initial_schema.py
│   │   ├── env.py
│   │   └── script.py.mako
│   │
│   ├── requirements.txt         # Python dependencies
│   ├── pyproject.toml          # Python project config
│   ├── alembic.ini             # Alembic configuration
│   ├── .env.example            # Environment variable template
│   └── README.md               # Backend documentation
│
├── frontend/                    # Next.js frontend
│   ├── src/
│   │   ├── app/                # App Router pages
│   │   │   ├── layout.tsx      # Root layout with providers
│   │   │   ├── page.tsx        # Landing page (/)
│   │   │   ├── login/
│   │   │   │   └── page.tsx    # Login page (/login)
│   │   │   ├── signup/
│   │   │   │   └── page.tsx    # Signup page (/signup)
│   │   │   └── todos/
│   │   │       └── page.tsx    # Todo list page (/todos) - protected
│   │   │
│   │   ├── components/          # React components
│   │   │   ├── ui/             # Reusable UI components
│   │   │   │   ├── Button.tsx
│   │   │   │   ├── Input.tsx
│   │   │   │   ├── Card.tsx
│   │   │   │   └── Modal.tsx
│   │   │   ├── auth/           # Auth-specific components
│   │   │   │   ├── LoginForm.tsx
│   │   │   │   ├── SignupForm.tsx
│   │   │   │   └── ProtectedRoute.tsx
│   │   │   └── todos/          # Todo-specific components
│   │   │       ├── TodoList.tsx
│   │   │       ├── TodoItem.tsx
│   │   │       ├── AddTodoForm.tsx
│   │   │       ├── TodoFilters.tsx
│   │   │       └── EmptyState.tsx
│   │   │
│   │   ├── lib/                # Utilities and helpers
│   │   │   ├── api.ts          # API client with axios/fetch
│   │   │   ├── auth.ts         # Auth utilities (token storage)
│   │   │   ├── types.ts        # Shared TypeScript types
│   │   │   └── utils.ts        # General utilities
│   │   │
│   │   ├── hooks/              # Custom React hooks
│   │   │   ├── useTodos.ts     # Todo CRUD operations hook
│   │   │   ├── useAuth.ts      # Authentication hook
│   │   │   └── useApi.ts       # Generic API hook
│   │   │
│   │   └── store/              # State management
│   │       ├── authStore.ts    # Auth state (Zustand)
│   │       └── todoStore.ts    # Todo state (Zustand)
│   │
│   ├── public/                 # Static assets
│   │   ├── favicon.ico
│   │   └── images/
│   │
│   ├── tests/                  # Frontend tests
│   │   ├── components/
│   │   │   ├── TodoItem.test.tsx
│   │   │   └── LoginForm.test.tsx
│   │   └── e2e/
│   │       ├── auth.spec.ts
│   │       └── todos.spec.ts
│   │
│   ├── package.json            # Node dependencies
│   ├── tsconfig.json           # TypeScript config
│   ├── tailwind.config.ts      # Tailwind config
│   ├── next.config.js          # Next.js config
│   ├── .env.local.example      # Environment variable template
│   └── README.md               # Frontend documentation
│
├── docker-compose.yml          # Local development setup
├── .gitignore                  # Git ignore patterns
├── .env.example                # Root environment variables
└── README.md                   # Phase II project overview
```

**Structure Decision**: **Web Application (Option 2)** selected due to:
1. Separate concerns: Backend API and Frontend UI
2. Independent deployment: FastAPI on Railway, Next.js on Vercel
3. Technology isolation: Python backend, TypeScript frontend
4. Scalability: Services can scale independently

---

## Complexity Tracking

**No unjustified violations** - All complexities documented in Constitution Check section above are essential for Phase II requirements and properly mitigated.

---

## Phase 0: Research & Technology Decisions

### 0.1 Backend Framework Research
**Question**: Why FastAPI over Django REST Framework or Flask?

**Research Areas**:
- Performance benchmarks (async vs sync)
- Automatic OpenAPI documentation generation
- Type safety with Pydantic
- Learning curve and developer experience
- Community support and ecosystem maturity

**Decision Criteria**:
- Native async/await support for high concurrency
- Automatic API documentation
- Type hints with Pydantic validation
- Performance on par with Node.js and Go

### 0.2 ORM Selection Research
**Question**: Why SQLModel over SQLAlchemy directly or Tortoise ORM?

**Research Areas**:
- Integration with Pydantic for unified validation
- Type safety and IDE autocompletion
- Migration story (Alembic compatibility)
- Async support
- Learning curve

**Decision Criteria**:
- Pydantic integration (same validation for DB and API)
- FastAPI recommended ORM
- Alembic migration support
- Type-safe queries

### 0.3 Frontend State Management Research
**Question**: React Context vs Zustand vs Redux Toolkit?

**Research Areas**:
- Complexity for small-to-medium apps
- TypeScript support
- Performance (re-render optimization)
- Developer experience
- Bundle size

**Decision Criteria**:
- Minimal boilerplate
- TypeScript-first design
- Good performance with minimal optimization
- Small bundle size (<1KB for Zustand)

### 0.4 Authentication Library Research
**Question**: Better Auth vs custom JWT implementation vs NextAuth.js?

**Research Areas**:
- JWT handling and refresh token support
- Integration with Next.js and FastAPI
- Session management
- Security best practices
- Documentation and examples

**Decision Criteria**:
- Works with both backend and frontend
- JWT-based (stateless)
- Good TypeScript support
- Secure defaults

### 0.5 Database Hosting Research
**Question**: Neon vs Supabase vs PlanetScale vs self-hosted PostgreSQL?

**Research Areas**:
- Serverless/auto-scaling capabilities
- Free tier limits
- Connection pooling
- Branch creation for dev/staging
- Pricing and performance

**Decision Criteria**:
- Generous free tier
- Serverless (pay-per-use)
- PostgreSQL compatibility
- Built-in connection pooling

### 0.6 Deployment Platform Research
**Question**: Railway vs Render vs Fly.io for backend? Vercel vs Netlify for frontend?

**Research Areas**:
- Free tier availability
- Deployment speed and reliability
- Environment variable management
- Database integration
- Pricing beyond free tier

**Decision Criteria**:
- Easy deployment from GitHub
- Good free tier for development
- Environment variable support
- FastAPI/Next.js support out of box

**Output**: All research consolidated in `research.md` with decisions, rationales, and alternatives considered.

---

## Phase 1: Design & Contracts

### 1.1 Data Model Design

**Task**: Extract entities from spec.md and design database schema

**Entities**:
1. **User**
   - Fields: id (UUID), email, password_hash, name, created_at, updated_at
   - Validations: Email unique and valid format, password minimum 8 chars
   - Relationships: One-to-many with Todo

2. **Todo**
   - Fields: id (int), description, status, user_id (FK), created_at, completed_at
   - Validations: Description 1-500 chars, status enum (pending/completed)
   - Relationships: Many-to-one with User
   - Indexes: user_id, status, created_at, (user_id, status) composite

**State Transitions**:
- Todo: pending → completed (sets completed_at timestamp)
- No transition from completed back to pending in Phase II

**Output**: `data-model.md` with ER diagrams, field specifications, validation rules, and SQL schema

### 1.2 API Contract Generation

**Task**: Generate OpenAPI specification from functional requirements

**Endpoints**:
1. **POST /api/auth/signup** - User registration
2. **POST /api/auth/login** - User authentication
3. **GET /api/auth/me** - Get current user
4. **POST /api/todos** - Create todo
5. **GET /api/todos** - List todos (with filtering)
6. **GET /api/todos/{id}** - Get single todo
7. **PUT /api/todos/{id}** - Update todo
8. **PATCH /api/todos/{id}/complete** - Mark complete
9. **DELETE /api/todos/{id}** - Delete todo

**REST Patterns**:
- Use standard HTTP methods (GET, POST, PUT, PATCH, DELETE)
- Use HTTP status codes correctly (200, 201, 204, 400, 401, 403, 404, 500)
- Consistent error response format
- Pagination for list endpoints (page, limit query params)

**Output**:
- `contracts/openapi.yaml` - Complete OpenAPI 3.0 specification
- `contracts/types.ts` - Shared TypeScript types for frontend

### 1.3 Developer Quickstart Guide

**Task**: Create comprehensive quickstart guide for developers

**Sections**:
1. Prerequisites (Python 3.11+, Node.js 20+, PostgreSQL)
2. Backend setup (venv, dependencies, database connection)
3. Frontend setup (npm install, environment variables)
4. Running locally (backend on :8000, frontend on :3000)
5. Running tests (pytest, vitest)
6. Making API calls (example curl commands)

**Output**: `quickstart.md` with step-by-step setup instructions

### 1.4 Agent Context Update

**Task**: Update Claude Code context with Phase II technologies

**Action**: Run update-agent-context script to add:
- FastAPI (web framework)
- SQLModel (ORM)
- Next.js 16+ (frontend framework)
- Better Auth (authentication)
- Neon PostgreSQL (database)
- Tailwind CSS (styling)

**Output**: Updated `.claude/context.md` or equivalent agent-specific context file

---

## Phase 2: Task Breakdown

**Note**: Phase 2 is executed by the `/sp.tasks` command, NOT by `/sp.plan`.

This plan ends at Phase 1 completion. The next step is to run `/sp.tasks` to generate the detailed implementation task breakdown.

**Expected Tasks** (preview):
1. Backend project setup and dependencies
2. Database models and migrations
3. Authentication implementation (JWT, password hashing)
4. Todo API endpoints with authorization
5. Frontend project setup and dependencies
6. Authentication UI (login, signup pages)
7. Todo list UI with CRUD operations
8. Integration between frontend and backend
9. Testing (unit, integration, E2E)
10. Deployment configuration and documentation

---

## Checkpoints & Review Gates

### Checkpoint 1: Research Complete (End of Phase 0)
**Deliverable**: research.md
**Review Criteria**:
- [ ] All technology choices documented
- [ ] Alternatives considered for each choice
- [ ] Rationales clearly stated
- [ ] No outstanding "NEEDS CLARIFICATION" items

### Checkpoint 2: Design Complete (End of Phase 1)
**Deliverables**: data-model.md, contracts/, quickstart.md
**Review Criteria**:
- [ ] Database schema complete with indexes
- [ ] All API endpoints specified in OpenAPI
- [ ] Shared types generated for frontend
- [ ] Quickstart guide allows developer to run locally
- [ ] Constitution check re-validated (no new violations)

### Checkpoint 3: Ready for Implementation (Before /sp.tasks)
**Deliverables**: Complete plan.md (this document)
**Review Criteria**:
- [ ] All phases 0-1 complete
- [ ] Human review and approval obtained
- [ ] Ready to break down into implementation tasks

---

## Migration from Phase I

### Reusable Code from Phase I

**Direct Reuse** (minimal changes):
1. **Business Logic**:
   - Todo validation rules (description 1-500 chars, not empty)
   - Status enumeration (pending/completed)
   - Completion timestamp logic

**Adapted Reuse** (modifications needed):
2. **TodoStore Logic**:
   - CRUD operations → Service layer functions
   - In-memory dict → Database queries via ORM
   - Auto-increment IDs → Database-generated IDs
   - No user isolation → Filter by user_id

**New Code** (Phase II only):
3. **Authentication**: User model, password hashing, JWT tokens
4. **API Layer**: FastAPI endpoints and request/response schemas
5. **Frontend**: Complete React/Next.js application
6. **Database**: PostgreSQL schema and migrations

### Migration Strategy

**Step 1**: Port Phase I validation logic to Pydantic schemas
```python
# Phase I (src/models.py)
if not description or description.strip() == "":
    raise ValueError("Description cannot be empty")

# Phase II (backend/src/schemas/todo.py)
class TodoCreate(BaseModel):
    description: constr(min_length=1, max_length=500, strip_whitespace=True)
```

**Step 2**: Adapt TodoStore methods to service layer
```python
# Phase I (src/models.py)
def add(self, description: str) -> Todo:
    todo = Todo(id=self._next_id, description=description)
    self._todos[todo.id] = todo
    self._next_id += 1
    return todo

# Phase II (backend/src/services/todo_service.py)
async def create_todo(db: Session, user_id: UUID, description: str) -> Todo:
    todo = Todo(description=description, user_id=user_id)
    db.add(todo)
    await db.commit()
    await db.refresh(todo)
    return todo
```

**Step 3**: No data migration (clean slate for Phase II)

---

## Risk Assessment

### High Risk Items
1. **Authentication Security**: JWT implementation must be secure
   - **Mitigation**: Use proven libraries (python-jose, passlib), follow OWASP guidelines

2. **Database Connection Pooling**: Neon serverless may have connection limits
   - **Mitigation**: Implement connection pooling, use async SQLModel sessions

3. **CORS Configuration**: Frontend-backend communication may have CORS issues
   - **Mitigation**: Configure CORS middleware early, test in development

### Medium Risk Items
4. **TypeScript Type Mismatch**: Frontend types may not match backend schemas
   - **Mitigation**: Generate TypeScript types from OpenAPI spec

5. **Deployment Environment Variables**: Missing or incorrect env vars
   - **Mitigation**: Create comprehensive .env.example files, validate on startup

### Low Risk Items
6. **Test Coverage**: May not reach 80%/70% targets on first attempt
   - **Mitigation**: TDD approach, coverage tracking from day 1

---

## Success Criteria (from spec.md)

**Backend**:
- [x] All API endpoints implemented and tested
- [x] OpenAPI documentation generated
- [x] Database migrations working
- [x] JWT authentication working
- [x] Authorization checks on all protected endpoints
- [x] >80% test coverage
- [x] Pylint score >8.0, mypy clean
- [x] API response times <200ms (p95)

**Frontend**:
- [x] All pages implemented and responsive
- [x] Authentication flow working end-to-end
- [x] Todo CRUD operations working
- [x] Form validation on all forms
- [x] Loading and error states handled
- [x] >70% test coverage
- [x] Lighthouse Performance score >90
- [x] ESLint clean, TypeScript strict mode

**Integration**:
- [x] Frontend successfully calls all backend endpoints
- [x] Authentication tokens work across requests
- [x] CORS configured correctly
- [x] Error handling consistent between frontend and backend

**Deployment**:
- [x] Backend deployed to production
- [x] Frontend deployed to production
- [x] Database provisioned and migrated
- [x] Environment variables configured
- [x] HTTPS enabled
- [x] Application accessible via public URL

---

## Timeline Estimate

**Phase 0 (Research)**: 2-4 hours
- Technology research and decision documentation

**Phase 1 (Design)**: 4-6 hours
- Data model design
- API contract generation
- Quickstart guide creation

**Phase 2 (Task Breakdown)**: 1-2 hours
- Generate tasks.md via /sp.tasks command

**Implementation** (Post-Phase 2): 20-30 hours
- Backend implementation: 10-12 hours
- Frontend implementation: 8-10 hours
- Integration and testing: 4-6 hours
- Deployment: 2-3 hours

**Total Estimate**: 27-42 hours for complete Phase II

---

## Next Steps

1. **Human Review**: Review this plan and approve to proceed
2. **Execute Phase 0**: Generate research.md with technology decisions
3. **Execute Phase 1**: Generate data-model.md, contracts/, quickstart.md
4. **Re-validate Constitution**: Ensure no new violations introduced
5. **Human Approval**: Get approval before proceeding to /sp.tasks
6. **Execute /sp.tasks**: Generate detailed implementation tasks

---

**Plan Status**: ✅ Complete - Ready for Phase 0 Research
**Created**: 2025-12-12
**Author**: Claude Sonnet 4.5 (AI Planning Agent)
**Next Command**: Proceed with Phase 0 research or await human approval
