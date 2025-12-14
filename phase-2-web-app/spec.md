# Phase II: Full-Stack Web Application - Specifications

**Project**: Evolution of Todo Hackathon
**Phase**: II - Full-Stack Web Application
**Version**: 1.0.0
**Status**: Planning
**Last Updated**: 2025-12-12

---

## Table of Contents

1. [Overview](#overview)
2. [Objectives](#objectives)
3. [Technology Stack](#technology-stack)
4. [Architecture](#architecture)
5. [User Stories](#user-stories)
6. [Functional Requirements](#functional-requirements)
7. [Non-Functional Requirements](#non-functional-requirements)
8. [API Specifications](#api-specifications)
9. [Database Schema](#database-schema)
10. [Authentication & Authorization](#authentication--authorization)
11. [Frontend Specifications](#frontend-specifications)
12. [Success Criteria](#success-criteria)
13. [Migration from Phase I](#migration-from-phase-i)
14. [Testing Requirements](#testing-requirements)
15. [Deployment](#deployment)

---

## Overview

Phase II transforms the Phase I CLI application into a modern, production-ready full-stack web application. This phase introduces:

- **Multi-user support** with authentication and authorization
- **Persistent database storage** replacing local JSON files
- **RESTful API backend** built with FastAPI
- **Modern web frontend** built with Next.js 16+
- **Real-time updates** and responsive UI
- **Production deployment** on cloud infrastructure

**What Changes from Phase I:**
- ✅ CLI interface → Web UI (Next.js)
- ✅ JSON file storage → PostgreSQL database
- ✅ Single user → Multi-user with authentication
- ✅ Local execution → Cloud-hosted application
- ✅ Manual testing → Automated E2E tests

**What Stays from Phase I:**
- ✅ Core business logic (Todo and TodoStore concepts)
- ✅ CRUD operations (add, list, complete, update, delete)
- ✅ Validation rules and error handling
- ✅ Test-driven development approach

---

## Objectives

### Primary Objectives

1. **Enable Multi-User Access**
   - Implement user authentication (signup/signin)
   - Isolate user data with proper authorization
   - Support concurrent users

2. **Build Production-Ready Backend**
   - FastAPI REST API with OpenAPI documentation
   - PostgreSQL database with proper migrations
   - Comprehensive error handling and validation

3. **Create Modern Web Frontend**
   - Next.js 16+ with App Router
   - Responsive design (mobile-first)
   - Real-time UI updates
   - Accessible and intuitive interface

4. **Ensure Data Persistence**
   - Reliable PostgreSQL storage
   - Data integrity and consistency
   - Automatic backups

5. **Maintain Phase I Quality**
   - >80% test coverage
   - E2E test suite
   - API documentation
   - Performance benchmarks

### Secondary Objectives

- Set up CI/CD pipeline
- Implement rate limiting and security best practices
- Create comprehensive API documentation
- Establish monitoring and logging
- Prepare for Phase III AI integration

---

## Technology Stack

### Backend Stack

| Component | Technology | Version | Purpose |
|-----------|-----------|---------|---------|
| **API Framework** | FastAPI | 0.104+ | High-performance async REST API |
| **Database** | PostgreSQL (Neon) | 15+ | Serverless PostgreSQL database |
| **ORM** | SQLModel | 0.0.14+ | Type-safe ORM with Pydantic integration |
| **Authentication** | Better Auth | Latest | JWT-based authentication library |
| **Validation** | Pydantic | 2.5+ | Data validation and serialization |
| **Testing** | pytest + httpx | Latest | API testing framework |
| **Migration** | Alembic | Latest | Database migration tool |

**Why FastAPI?**
- Automatic OpenAPI/Swagger documentation
- Native async/await support
- Type hints with Pydantic validation
- High performance (on par with Node.js and Go)
- Easy integration with SQLModel

**Why Neon PostgreSQL?**
- Serverless (pay-per-use, auto-scaling)
- Built-in connection pooling
- Branch creation for dev/staging
- Generous free tier
- Compatible with standard PostgreSQL tools

### Frontend Stack

| Component | Technology | Version | Purpose |
|-----------|-----------|---------|---------|
| **Framework** | Next.js | 16+ | React framework with App Router |
| **Language** | TypeScript | 5.3+ | Type-safe JavaScript |
| **UI Library** | React | 19+ | Component-based UI |
| **Styling** | Tailwind CSS | 3.4+ | Utility-first CSS framework |
| **HTTP Client** | Fetch API / Axios | Native / 1.6+ | API communication |
| **State Management** | React Context / Zustand | Native / 4.4+ | Global state management |
| **Forms** | React Hook Form | 7.49+ | Form handling and validation |
| **Testing** | Vitest + Testing Library | Latest | Component and E2E testing |

**Why Next.js 16+ with App Router?**
- Server-side rendering (SSR) and static generation (SSG)
- Built-in routing with file-system based structure
- API routes (optional, we'll use separate FastAPI backend)
- Image optimization and performance features
- Excellent TypeScript support

**Why Tailwind CSS?**
- Rapid development with utility classes
- Consistent design system
- Excellent responsive design support
- Small production bundle size
- No CSS naming conflicts

### Development Tools

- **Monorepo Structure**: `frontend/` and `backend/` directories
- **Package Manager**: pnpm (frontend), pip (backend)
- **Code Quality**: ESLint, Prettier (frontend); Black, pylint, mypy (backend)
- **Version Control**: Git with conventional commits
- **CI/CD**: GitHub Actions
- **Documentation**: OpenAPI (backend), Storybook (frontend components)

---

## Architecture

### High-Level Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                         PHASE II                            │
│                    Web Application Layer                     │
└─────────────────────────────────────────────────────────────┘

┌──────────────────┐         ┌──────────────────┐         ┌──────────────┐
│                  │         │                  │         │              │
│   Next.js Web    │ ◄────► │  FastAPI Backend │ ◄────► │  PostgreSQL  │
│     Frontend     │  HTTPS  │    REST API      │   SQL   │  (Neon)      │
│                  │         │                  │         │              │
└──────────────────┘         └──────────────────┘         └──────────────┘
        │                            │                            │
        │                            │                            │
    Browser                      Python                      Database
   (React UI)                  (Business Logic)             (User Data)
```

### Directory Structure

```
phase-2-web-app/
├── backend/                      # FastAPI backend
│   ├── src/
│   │   ├── api/                 # API routes
│   │   │   ├── __init__.py
│   │   │   ├── auth.py          # Authentication endpoints
│   │   │   ├── todos.py         # Todo CRUD endpoints
│   │   │   └── users.py         # User management endpoints
│   │   ├── models/              # Database models
│   │   │   ├── __init__.py
│   │   │   ├── user.py          # User model
│   │   │   └── todo.py          # Todo model
│   │   ├── schemas/             # Pydantic schemas
│   │   │   ├── __init__.py
│   │   │   ├── auth.py          # Auth request/response schemas
│   │   │   ├── todo.py          # Todo schemas
│   │   │   └── user.py          # User schemas
│   │   ├── services/            # Business logic
│   │   │   ├── __init__.py
│   │   │   ├── auth_service.py  # Authentication logic
│   │   │   └── todo_service.py  # Todo business logic (from Phase I)
│   │   ├── core/                # Core configuration
│   │   │   ├── __init__.py
│   │   │   ├── config.py        # Settings and environment
│   │   │   ├── database.py      # Database connection
│   │   │   └── security.py      # JWT and password hashing
│   │   ├── middleware/          # Custom middleware
│   │   │   ├── __init__.py
│   │   │   └── auth_middleware.py
│   │   └── main.py              # FastAPI application entry
│   ├── tests/                   # Backend tests
│   │   ├── __init__.py
│   │   ├── conftest.py         # Pytest fixtures
│   │   ├── test_auth.py        # Auth endpoint tests
│   │   ├── test_todos.py       # Todo endpoint tests
│   │   └── test_services.py    # Service layer tests
│   ├── alembic/                 # Database migrations
│   │   ├── versions/
│   │   └── env.py
│   ├── requirements.txt         # Python dependencies
│   ├── pyproject.toml          # Python project config
│   ├── alembic.ini             # Alembic configuration
│   └── README.md               # Backend documentation
│
├── frontend/                    # Next.js frontend
│   ├── src/
│   │   ├── app/                # App Router pages
│   │   │   ├── layout.tsx      # Root layout
│   │   │   ├── page.tsx        # Home page
│   │   │   ├── login/
│   │   │   │   └── page.tsx    # Login page
│   │   │   ├── signup/
│   │   │   │   └── page.tsx    # Signup page
│   │   │   └── todos/
│   │   │       └── page.tsx    # Todo list page
│   │   ├── components/          # React components
│   │   │   ├── ui/             # Reusable UI components
│   │   │   ├── todos/          # Todo-specific components
│   │   │   └── auth/           # Auth-specific components
│   │   ├── lib/                # Utilities and helpers
│   │   │   ├── api.ts          # API client
│   │   │   ├── auth.ts         # Auth utilities
│   │   │   └── types.ts        # TypeScript types
│   │   ├── hooks/              # Custom React hooks
│   │   │   ├── useTodos.ts
│   │   │   └── useAuth.ts
│   │   └── store/              # State management
│   │       └── authStore.ts
│   ├── public/                 # Static assets
│   ├── tests/                  # Frontend tests
│   │   ├── components/
│   │   └── e2e/
│   ├── package.json            # Node dependencies
│   ├── tsconfig.json           # TypeScript config
│   ├── tailwind.config.ts      # Tailwind config
│   ├── next.config.js          # Next.js config
│   └── README.md               # Frontend documentation
│
├── specs/                       # Specification documents
│   ├── features/
│   │   ├── task-crud.md        # Task CRUD specifications
│   │   └── authentication.md    # Auth specifications
│   ├── api/
│   │   └── rest-endpoints.md   # API contract
│   └── database/
│       └── schema.md           # Database schema
│
├── spec.md                      # This file - Phase II specifications
├── task.md                      # Task breakdown
├── plan.md                      # Implementation plan
├── implementation.md            # Implementation log
├── README.md                    # Project overview
└── docker-compose.yml          # Local development setup
```

### Component Interaction Flow

**1. User Authentication Flow:**
```
User → Frontend (Login Form) → Backend (/api/auth/login)
    → Database (verify credentials) → Backend (generate JWT)
    → Frontend (store token) → Redirect to Todo List
```

**2. Todo CRUD Flow:**
```
User → Frontend (Todo List) → Backend (/api/todos) + JWT
    → Middleware (verify JWT, extract user_id)
    → Service Layer (business logic from Phase I)
    → Database (persist todo with user_id)
    → Frontend (update UI)
```

---

## User Stories

### Epic 1: User Authentication

**US-201: User Registration**
- **As a** new user
- **I want to** create an account with email and password
- **So that** I can start managing my personal todos

**Acceptance Criteria:**
- [x] User can visit signup page at `/signup`
- [x] Email field validates proper email format
- [x] Password must be at least 8 characters
- [x] Password confirmation must match
- [x] Duplicate email shows friendly error message
- [x] Successful signup redirects to login
- [x] User receives welcome message

**US-202: User Login**
- **As a** registered user
- **I want to** sign in with my credentials
- **So that** I can access my personal todos

**Acceptance Criteria:**
- [x] User can visit login page at `/login`
- [x] Invalid credentials show clear error message
- [x] Successful login redirects to todo list
- [x] JWT token stored securely (httpOnly cookie or localStorage with XSS protection)
- [x] Token includes user_id and expiration
- [x] "Remember me" option for longer sessions

**US-203: User Logout**
- **As a** logged-in user
- **I want to** sign out of my account
- **So that** my todos remain private on shared devices

**Acceptance Criteria:**
- [x] Logout button visible in navigation
- [x] Clicking logout clears authentication token
- [x] User redirected to login page
- [x] Subsequent API calls return 401 Unauthorized

### Epic 2: Multi-User Todo Management

**US-204: View Personal Todos**
- **As a** logged-in user
- **I want to** see only my todos
- **So that** I have a private workspace

**Acceptance Criteria:**
- [x] Todo list shows only current user's todos
- [x] Todos ordered by creation date (newest first)
- [x] Empty state shows helpful message: "No todos yet. Create your first one!"
- [x] Each todo shows: description, status, created date
- [x] Completed todos visually distinct (strikethrough, different color)

**US-205: Add Todo via Web UI**
- **As a** logged-in user
- **I want to** add a new todo through a web form
- **So that** I can quickly capture tasks

**Acceptance Criteria:**
- [x] Input field always visible at top of page
- [x] Pressing Enter or clicking "Add" button creates todo
- [x] New todo appears at top of list immediately
- [x] Empty input shows validation error
- [x] Description limited to 500 characters
- [x] Success feedback (animation or message)

**US-206: Complete Todo via Web UI**
- **As a** logged-in user
- **I want to** mark a todo as complete with one click
- **So that** I can track my progress

**Acceptance Criteria:**
- [x] Checkbox or button next to each todo
- [x] Click toggles todo between pending/completed
- [x] Visual feedback (animation, color change)
- [x] Completed timestamp recorded
- [x] Change persists after page refresh

**US-207: Update Todo via Web UI**
- **As a** logged-in user
- **I want to** edit a todo's description inline
- **So that** I can correct mistakes or update details

**Acceptance Criteria:**
- [x] Double-click or "Edit" button enables editing
- [x] Text becomes editable input field
- [x] Save button or Enter key saves changes
- [x] Escape key or Cancel button discards changes
- [x] Empty description shows validation error

**US-208: Delete Todo via Web UI**
- **As a** logged-in user
- **I want to** delete a todo permanently
- **So that** I can remove tasks I no longer need

**Acceptance Criteria:**
- [x] Delete button visible for each todo
- [x] Confirmation dialog prevents accidental deletion
- [x] Todo removed from list immediately
- [x] Cannot be undone (warn user)
- [x] Success feedback message

**US-209: Filter Todos by Status**
- **As a** logged-in user
- **I want to** filter todos by pending/completed
- **So that** I can focus on active tasks

**Acceptance Criteria:**
- [x] Filter tabs/buttons: "All", "Pending", "Completed"
- [x] Active filter highlighted visually
- [x] Filter updates list instantly
- [x] Filter state persists during session
- [x] URL reflects current filter (?status=pending)

### Epic 3: User Experience

**US-210: Responsive Design**
- **As a** mobile user
- **I want to** use the app on my phone
- **So that** I can manage todos on the go

**Acceptance Criteria:**
- [x] Mobile-first design (320px minimum width)
- [x] Touch-friendly buttons (min 44x44px)
- [x] Responsive layout (mobile, tablet, desktop)
- [x] No horizontal scrolling
- [x] Font sizes readable on small screens

**US-211: Real-time Updates**
- **As a** logged-in user
- **I want to** see updates without refreshing
- **So that** I have a smooth experience

**Acceptance Criteria:**
- [x] New todos appear instantly
- [x] Status changes reflect immediately
- [x] Deleted todos removed from view instantly
- [x] Loading states shown during API calls
- [x] Error states handled gracefully

**US-212: Offline Handling**
- **As a** user with intermittent connectivity
- **I want to** see clear error messages when offline
- **So that** I understand why actions fail

**Acceptance Criteria:**
- [x] Network errors show user-friendly message
- [x] Retry mechanism for failed requests
- [x] No silent failures
- [x] Indicate when back online

---

## Functional Requirements

### Authentication & Authorization (FR-200 series)

**FR-201: User Registration**
- API endpoint: `POST /api/auth/signup`
- Required fields: email, password, name (optional)
- Email must be unique in database
- Password hashed with bcrypt (cost factor: 12)
- Returns: user object (without password) and JWT token

**FR-202: User Login**
- API endpoint: `POST /api/auth/login`
- Required fields: email, password
- Returns: JWT token valid for 24 hours
- Failed attempts logged for security monitoring

**FR-203: Token Validation**
- All protected endpoints require valid JWT token
- Token must contain: user_id, email, expiration
- Expired tokens return 401 Unauthorized
- Invalid tokens return 401 Unauthorized

**FR-204: Password Security**
- Minimum 8 characters
- Must contain: uppercase, lowercase, number, special character
- Passwords never stored in plain text
- Password reset functionality (optional for Phase II)

### Todo Management (FR-300 series)

**FR-301: Create Todo**
- API endpoint: `POST /api/todos`
- Authentication required
- Request body: `{ "description": string }`
- Validation: description 1-500 characters, not empty
- Returns: created todo with id, user_id, created_at

**FR-302: List Todos**
- API endpoint: `GET /api/todos`
- Authentication required
- Query parameters: `?status=pending|completed` (optional)
- Returns: array of todos belonging to authenticated user
- Ordered by created_at descending

**FR-303: Get Single Todo**
- API endpoint: `GET /api/todos/{todo_id}`
- Authentication required
- Authorization: user can only access own todos
- Returns: todo object or 404 Not Found

**FR-304: Update Todo**
- API endpoint: `PUT /api/todos/{todo_id}`
- Authentication required
- Authorization: user can only update own todos
- Request body: `{ "description": string }` (optional), `{ "status": "pending"|"completed" }` (optional)
- Returns: updated todo object

**FR-305: Complete Todo**
- API endpoint: `PATCH /api/todos/{todo_id}/complete`
- Authentication required
- Authorization: user can only complete own todos
- Sets status to "completed", sets completed_at timestamp
- Returns: updated todo object

**FR-306: Delete Todo**
- API endpoint: `DELETE /api/todos/{todo_id}`
- Authentication required
- Authorization: user can only delete own todos
- Permanent deletion (no soft delete in Phase II)
- Returns: 204 No Content

### Frontend Requirements (FR-400 series)

**FR-401: Protected Routes**
- `/todos` page requires authentication
- Unauthenticated users redirected to `/login`
- After login, redirect to originally requested page

**FR-402: Form Validation**
- Client-side validation before API calls
- Real-time validation feedback
- Clear error messages for each field
- Disabled submit buttons during API calls

**FR-403: Loading States**
- Show loading indicators during async operations
- Disable interactive elements during loading
- Skeleton loaders for list items

**FR-404: Error Handling**
- Display API errors to user
- Differentiate between client errors (400) and server errors (500)
- Retry mechanism for network failures
- Log errors for debugging

---

## Non-Functional Requirements

### Performance (NFR-200 series)

**NFR-201: API Response Time**
- 95th percentile response time < 200ms
- 99th percentile response time < 500ms
- Todo list endpoint < 100ms for up to 1000 todos

**NFR-202: Frontend Load Time**
- First Contentful Paint (FCP) < 1.5s
- Time to Interactive (TTI) < 3s
- Lighthouse Performance score > 90

**NFR-203: Database Query Performance**
- All queries use proper indexes
- No N+1 query problems
- Query execution plans reviewed

### Security (NFR-300 series)

**NFR-301: Authentication Security**
- JWT tokens signed with RS256 algorithm
- Tokens expire after 24 hours
- Refresh token mechanism (optional for Phase II)
- HTTPS only in production

**NFR-302: Password Security**
- bcrypt with cost factor 12
- Password complexity requirements enforced
- No password hints or recovery questions
- Rate limiting on authentication endpoints

**NFR-303: Authorization**
- User can only access own todos
- Server-side authorization checks (never trust client)
- API returns 403 Forbidden for authorization failures

**NFR-304: API Security**
- CORS configured for frontend domain only
- Rate limiting: 100 requests per minute per user
- Input validation and sanitization
- SQL injection prevention (ORM parameterized queries)
- XSS prevention (proper output encoding)

### Reliability (NFR-400 series)

**NFR-401: Uptime**
- Target: 99.5% uptime (3.65 hours downtime per month)
- Database automatic backups daily
- Graceful error handling (no 500 errors for client mistakes)

**NFR-402: Data Integrity**
- Database transactions for multi-step operations
- Foreign key constraints enforced
- Cascading deletes configured properly

**NFR-403: Error Logging**
- All errors logged with context
- Error tracking system (e.g., Sentry)
- Alerting for critical errors

### Scalability (NFR-500 series)

**NFR-501: Concurrent Users**
- Support 100 concurrent users without degradation
- Database connection pooling configured
- Stateless API (horizontal scaling possible)

**NFR-502: Data Volume**
- Support up to 10,000 todos per user
- Pagination for large datasets (100 items per page)
- Database indexes on user_id and created_at

### Maintainability (NFR-600 series)

**NFR-601: Code Quality**
- Backend: Pylint score >8.0, mypy clean, 100% type hints
- Frontend: ESLint zero errors, TypeScript strict mode
- Code review required for all changes

**NFR-602: Test Coverage**
- Backend: >80% code coverage
- Frontend: >70% code coverage
- E2E tests for critical user flows

**NFR-603: Documentation**
- OpenAPI documentation for all endpoints
- README with setup instructions
- Inline code documentation for complex logic

---

## API Specifications

### Authentication Endpoints

#### POST /api/auth/signup
**Description**: Register a new user

**Request:**
```json
{
  "email": "user@example.com",
  "password": "SecurePass123!",
  "name": "John Doe"  // optional
}
```

**Response (201 Created):**
```json
{
  "user": {
    "id": "uuid",
    "email": "user@example.com",
    "name": "John Doe",
    "created_at": "2025-12-12T10:30:00Z"
  },
  "token": "eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9..."
}
```

**Error Responses:**
- 400 Bad Request: Invalid input (email format, password requirements)
- 409 Conflict: Email already registered

#### POST /api/auth/login
**Description**: Authenticate user and receive JWT token

**Request:**
```json
{
  "email": "user@example.com",
  "password": "SecurePass123!"
}
```

**Response (200 OK):**
```json
{
  "user": {
    "id": "uuid",
    "email": "user@example.com",
    "name": "John Doe"
  },
  "token": "eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9..."
}
```

**Error Responses:**
- 400 Bad Request: Missing required fields
- 401 Unauthorized: Invalid credentials

#### GET /api/auth/me
**Description**: Get current authenticated user

**Headers:**
```
Authorization: Bearer <token>
```

**Response (200 OK):**
```json
{
  "id": "uuid",
  "email": "user@example.com",
  "name": "John Doe",
  "created_at": "2025-12-12T10:30:00Z"
}
```

**Error Responses:**
- 401 Unauthorized: Invalid or expired token

### Todo Endpoints

#### POST /api/todos
**Description**: Create a new todo

**Headers:**
```
Authorization: Bearer <token>
```

**Request:**
```json
{
  "description": "Buy groceries"
}
```

**Response (201 Created):**
```json
{
  "id": 1,
  "description": "Buy groceries",
  "status": "pending",
  "user_id": "uuid",
  "created_at": "2025-12-12T10:30:00Z",
  "completed_at": null
}
```

**Error Responses:**
- 400 Bad Request: Invalid description (empty or >500 chars)
- 401 Unauthorized: Missing or invalid token

#### GET /api/todos
**Description**: List user's todos with optional filtering

**Headers:**
```
Authorization: Bearer <token>
```

**Query Parameters:**
- `status`: "pending" | "completed" (optional)
- `page`: integer (default: 1)
- `limit`: integer (default: 100, max: 100)

**Response (200 OK):**
```json
{
  "todos": [
    {
      "id": 2,
      "description": "Write documentation",
      "status": "completed",
      "user_id": "uuid",
      "created_at": "2025-12-12T11:00:00Z",
      "completed_at": "2025-12-12T14:30:00Z"
    },
    {
      "id": 1,
      "description": "Buy groceries",
      "status": "pending",
      "user_id": "uuid",
      "created_at": "2025-12-12T10:30:00Z",
      "completed_at": null
    }
  ],
  "total": 2,
  "page": 1,
  "pages": 1
}
```

**Error Responses:**
- 401 Unauthorized: Missing or invalid token

#### GET /api/todos/{todo_id}
**Description**: Get single todo by ID

**Headers:**
```
Authorization: Bearer <token>
```

**Response (200 OK):**
```json
{
  "id": 1,
  "description": "Buy groceries",
  "status": "pending",
  "user_id": "uuid",
  "created_at": "2025-12-12T10:30:00Z",
  "completed_at": null
}
```

**Error Responses:**
- 401 Unauthorized: Missing or invalid token
- 403 Forbidden: Todo belongs to different user
- 404 Not Found: Todo does not exist

#### PUT /api/todos/{todo_id}
**Description**: Update todo description and/or status

**Headers:**
```
Authorization: Bearer <token>
```

**Request:**
```json
{
  "description": "Buy organic groceries",  // optional
  "status": "completed"  // optional
}
```

**Response (200 OK):**
```json
{
  "id": 1,
  "description": "Buy organic groceries",
  "status": "completed",
  "user_id": "uuid",
  "created_at": "2025-12-12T10:30:00Z",
  "completed_at": "2025-12-12T15:45:00Z"
}
```

**Error Responses:**
- 400 Bad Request: Invalid input
- 401 Unauthorized: Missing or invalid token
- 403 Forbidden: Todo belongs to different user
- 404 Not Found: Todo does not exist

#### PATCH /api/todos/{todo_id}/complete
**Description**: Mark todo as completed (convenience endpoint)

**Headers:**
```
Authorization: Bearer <token>
```

**Response (200 OK):**
```json
{
  "id": 1,
  "description": "Buy groceries",
  "status": "completed",
  "user_id": "uuid",
  "created_at": "2025-12-12T10:30:00Z",
  "completed_at": "2025-12-12T15:45:00Z"
}
```

**Error Responses:**
- 401 Unauthorized: Missing or invalid token
- 403 Forbidden: Todo belongs to different user
- 404 Not Found: Todo does not exist

#### DELETE /api/todos/{todo_id}
**Description**: Permanently delete todo

**Headers:**
```
Authorization: Bearer <token>
```

**Response (204 No Content)**

**Error Responses:**
- 401 Unauthorized: Missing or invalid token
- 403 Forbidden: Todo belongs to different user
- 404 Not Found: Todo does not exist

---

## Database Schema

### Tables

#### users
```sql
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    name VARCHAR(255),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_users_email ON users(email);
```

**Fields:**
- `id`: Unique user identifier (UUID)
- `email`: User's email address (unique, used for login)
- `password_hash`: bcrypt hashed password
- `name`: Optional display name
- `created_at`: Account creation timestamp
- `updated_at`: Last profile update timestamp

#### todos
```sql
CREATE TABLE todos (
    id SERIAL PRIMARY KEY,
    description TEXT NOT NULL CHECK (length(description) > 0 AND length(description) <= 500),
    status VARCHAR(20) NOT NULL CHECK (status IN ('pending', 'completed')),
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    completed_at TIMESTAMP WITH TIME ZONE,

    CONSTRAINT fk_user FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

CREATE INDEX idx_todos_user_id ON todos(user_id);
CREATE INDEX idx_todos_status ON todos(status);
CREATE INDEX idx_todos_created_at ON todos(created_at DESC);
CREATE INDEX idx_todos_user_status ON todos(user_id, status);
```

**Fields:**
- `id`: Auto-incrementing todo identifier
- `description`: Todo text (1-500 characters)
- `status`: "pending" or "completed"
- `user_id`: Foreign key to users table
- `created_at`: Todo creation timestamp
- `completed_at`: Completion timestamp (NULL for pending todos)

**Indexes:**
- Primary key on `id`
- Index on `user_id` (for efficient user todo lookups)
- Index on `status` (for filtering)
- Index on `created_at` (for sorting)
- Composite index on `(user_id, status)` (for filtered queries)

**Constraints:**
- Foreign key to users with CASCADE delete (delete user → delete their todos)
- Check constraint on description length
- Check constraint on status values

### Migrations

**Migration 001: Initial Schema**
- Create users table
- Create todos table
- Add indexes

**Migration 002: Sample Data (Development Only)**
- Create test user account
- Create sample todos

---

## Authentication & Authorization

### JWT Token Structure

**Header:**
```json
{
  "alg": "RS256",
  "typ": "JWT"
}
```

**Payload:**
```json
{
  "user_id": "uuid",
  "email": "user@example.com",
  "exp": 1702396800,  // Expiration (Unix timestamp)
  "iat": 1702310400   // Issued at (Unix timestamp)
}
```

**Signing:**
- Algorithm: RS256 (RSA Signature with SHA-256)
- Private key stored in environment variable
- Public key used for verification

### Authentication Flow

1. **User Registration:**
   - Frontend: User submits signup form
   - Backend: Validate input, hash password, create user record
   - Backend: Generate JWT token
   - Frontend: Store token (localStorage or httpOnly cookie)
   - Frontend: Redirect to todo list

2. **User Login:**
   - Frontend: User submits login form
   - Backend: Validate credentials, verify password hash
   - Backend: Generate JWT token
   - Frontend: Store token
   - Frontend: Redirect to todo list

3. **Authenticated Requests:**
   - Frontend: Include token in Authorization header
   - Backend: Middleware verifies token signature and expiration
   - Backend: Extract user_id from token payload
   - Backend: Process request with user context
   - Backend: Return response

4. **Token Expiration:**
   - Frontend: Detect 401 Unauthorized response
   - Frontend: Clear stored token
   - Frontend: Redirect to login page

### Authorization Rules

**Rule 1: User Isolation**
- Users can ONLY access their own todos
- Server-side check: `todo.user_id == authenticated_user.id`
- Return 403 Forbidden for violation attempts

**Rule 2: Public vs Protected Endpoints**
- Public: `/api/auth/signup`, `/api/auth/login`
- Protected: All `/api/todos/*` endpoints, `/api/auth/me`

**Rule 3: Action Authorization**
- Create todo: Any authenticated user
- Read todo: Owner only
- Update todo: Owner only
- Delete todo: Owner only

---

## Frontend Specifications

### Pages

#### 1. Landing Page (`/`)
**Purpose**: Welcome page for unauthenticated users

**Layout:**
- Hero section with app description
- Call-to-action buttons: "Sign Up" and "Login"
- Feature highlights
- Footer with links

**Components:**
- `<Hero />`: Main hero section
- `<FeatureList />`: Feature highlights
- `<CTAButtons />`: Call-to-action buttons

#### 2. Login Page (`/login`)
**Purpose**: User authentication

**Layout:**
- Centered card with login form
- Email and password fields
- "Remember me" checkbox
- "Forgot password?" link (optional)
- "Sign Up" link

**Components:**
- `<LoginForm />`: Form with validation
- `<FormInput />`: Reusable input component
- `<Button />`: Submit button

**Validation:**
- Email: Required, valid email format
- Password: Required

**State Management:**
- Loading state during API call
- Error state for failed login
- Success redirect to `/todos`

#### 3. Signup Page (`/signup`)
**Purpose**: New user registration

**Layout:**
- Centered card with signup form
- Name field (optional)
- Email field
- Password field
- Password confirmation field
- Terms & conditions checkbox
- "Login" link

**Components:**
- `<SignupForm />`: Form with validation
- `<PasswordStrengthIndicator />`: Visual password strength
- `<FormInput />`: Reusable input component

**Validation:**
- Email: Required, valid format, unique (server-side)
- Password: Required, minimum 8 chars, complexity rules
- Password confirmation: Must match password

#### 4. Todo List Page (`/todos`)
**Purpose**: Main todo management interface (protected)

**Layout:**
- Header with app name and logout button
- Filter tabs (All, Pending, Completed)
- Add todo input at top
- Todo list with actions
- Empty state when no todos

**Components:**
- `<TodoHeader />`: Navigation and logout
- `<TodoFilters />`: Status filter tabs
- `<AddTodoForm />`: Input for new todos
- `<TodoList />`: List of todo items
- `<TodoItem />`: Individual todo with actions
- `<EmptyState />`: Show when no todos

**Features:**
- Real-time filtering
- Inline editing (double-click)
- Delete with confirmation
- Loading skeletons during fetch
- Error toast notifications

### Component Specifications

#### `<TodoItem />` Component

**Props:**
```typescript
interface TodoItemProps {
  todo: {
    id: number;
    description: string;
    status: 'pending' | 'completed';
    created_at: string;
    completed_at: string | null;
  };
  onComplete: (id: number) => Promise<void>;
  onUpdate: (id: number, description: string) => Promise<void>;
  onDelete: (id: number) => Promise<void>;
}
```

**Features:**
- Checkbox for completion toggle
- Text with strikethrough when completed
- Edit button (shows inline input)
- Delete button (shows confirmation dialog)
- Created date display
- Loading state during actions

**Styling:**
- Completed todos: gray text, strikethrough
- Pending todos: normal text
- Hover effects on buttons
- Smooth animations for state changes

### State Management

**Auth State:**
```typescript
interface AuthState {
  user: User | null;
  token: string | null;
  isAuthenticated: boolean;
  isLoading: boolean;
  error: string | null;

  login: (email: string, password: string) => Promise<void>;
  signup: (email: string, password: string, name?: string) => Promise<void>;
  logout: () => void;
  checkAuth: () => void;
}
```

**Todo State:**
```typescript
interface TodoState {
  todos: Todo[];
  filter: 'all' | 'pending' | 'completed';
  isLoading: boolean;
  error: string | null;

  fetchTodos: () => Promise<void>;
  addTodo: (description: string) => Promise<void>;
  updateTodo: (id: number, updates: Partial<Todo>) => Promise<void>;
  completeTodo: (id: number) => Promise<void>;
  deleteTodo: (id: number) => Promise<void>;
  setFilter: (filter: 'all' | 'pending' | 'completed') => void;
}
```

### API Client

**Location:** `src/lib/api.ts`

```typescript
class ApiClient {
  private baseURL: string;
  private token: string | null;

  // Auth methods
  async signup(email: string, password: string, name?: string): Promise<AuthResponse>;
  async login(email: string, password: string): Promise<AuthResponse>;
  async me(): Promise<User>;

  // Todo methods
  async getTodos(status?: 'pending' | 'completed'): Promise<Todo[]>;
  async createTodo(description: string): Promise<Todo>;
  async updateTodo(id: number, updates: Partial<Todo>): Promise<Todo>;
  async completeTodo(id: number): Promise<Todo>;
  async deleteTodo(id: number): Promise<void>;

  // Helper methods
  setToken(token: string): void;
  clearToken(): void;
  private handleResponse<T>(response: Response): Promise<T>;
  private handleError(error: any): never;
}
```

---

## Success Criteria

### Phase II Completion Checklist

**Backend:**
- [ ] All API endpoints implemented and tested
- [ ] OpenAPI documentation generated
- [ ] Database migrations working
- [ ] JWT authentication working
- [ ] Authorization checks on all protected endpoints
- [ ] >80% test coverage
- [ ] Pylint score >8.0, mypy clean
- [ ] API response times <200ms (p95)

**Frontend:**
- [ ] All pages implemented and responsive
- [ ] Authentication flow working end-to-end
- [ ] Todo CRUD operations working
- [ ] Form validation on all forms
- [ ] Loading and error states handled
- [ ] >70% test coverage
- [ ] Lighthouse Performance score >90
- [ ] ESLint clean, TypeScript strict mode

**Integration:**
- [ ] Frontend successfully calls all backend endpoints
- [ ] Authentication tokens work across requests
- [ ] CORS configured correctly
- [ ] Error handling consistent between frontend and backend

**Deployment:**
- [ ] Backend deployed to production
- [ ] Frontend deployed to production
- [ ] Database provisioned and migrated
- [ ] Environment variables configured
- [ ] HTTPS enabled
- [ ] Application accessible via public URL

**Documentation:**
- [ ] README updated with setup instructions
- [ ] API documentation complete
- [ ] Frontend component documentation
- [ ] Deployment guide created

**Testing:**
- [ ] All unit tests passing
- [ ] All integration tests passing
- [ ] E2E tests for critical flows
- [ ] Manual testing on mobile devices

---

## Migration from Phase I

### Reusable Components

**From Phase I CLI App:**

1. **Business Logic:**
   - `Todo` model validation rules
   - `TodoStore` CRUD operations logic
   - Status management (pending/completed)
   - ID generation strategy

2. **Validation Rules:**
   - Description: 1-500 characters, not empty
   - Status values: "pending" or "completed"
   - Error messages

### Migration Strategy

**Step 1: Set Up Backend Project**
- Create `backend/` directory
- Install FastAPI, SQLModel, Alembic
- Set up project structure

**Step 2: Implement Database Models**
- Create `User` model
- Create `Todo` model (extend Phase I model with user_id)
- Run migrations to create tables

**Step 3: Implement Authentication**
- Create auth endpoints (signup, login)
- Implement JWT token generation
- Create auth middleware

**Step 4: Migrate Todo Logic**
- Port Phase I `TodoStore` to service layer
- Implement Todo API endpoints
- Add authorization checks (user_id filtering)

**Step 5: Set Up Frontend Project**
- Create `frontend/` directory
- Install Next.js, TypeScript, Tailwind
- Set up project structure

**Step 6: Implement Frontend Features**
- Create authentication pages (login, signup)
- Create todo list page
- Implement API client
- Add state management

**Step 7: Integration Testing**
- Test authentication flow
- Test todo CRUD operations
- Test authorization (user isolation)
- Fix CORS issues

**Step 8: Deployment**
- Deploy backend to hosting platform
- Deploy frontend to Vercel/Netlify
- Configure environment variables
- Test production deployment

### Data Migration

**No Data Migration Needed:**
- Phase I uses local JSON files (per-user)
- Phase II uses database (multi-user)
- Users must re-create accounts and todos
- Option: Create import tool for power users

---

## Testing Requirements

### Backend Testing

**Unit Tests:**
- Test each service function (auth_service, todo_service)
- Test database models (validation, relationships)
- Test utility functions

**Integration Tests:**
- Test API endpoints with test database
- Test authentication middleware
- Test authorization checks
- Test error handling

**Coverage Target:** >80%

**Test Structure:**
```
tests/
├── conftest.py              # Pytest fixtures (test DB, test client)
├── test_auth.py            # Auth endpoint tests
├── test_todos.py           # Todo endpoint tests
├── test_services.py        # Service layer tests
└── test_models.py          # Model validation tests
```

### Frontend Testing

**Unit Tests:**
- Test utility functions
- Test hooks (useTodos, useAuth)
- Test API client

**Component Tests:**
- Test form validation
- Test button interactions
- Test loading/error states

**Integration Tests:**
- Test page navigation
- Test form submissions
- Test authentication flow

**E2E Tests:**
- Complete user signup flow
- Complete login and todo creation flow
- Complete todo CRUD operations

**Coverage Target:** >70%

### Test Data

**Test Users:**
```json
{
  "email": "test@example.com",
  "password": "TestPass123!",
  "name": "Test User"
}
```

**Test Todos:**
```json
[
  { "description": "Test Todo 1", "status": "pending" },
  { "description": "Test Todo 2", "status": "completed" }
]
```

---

## Deployment

### Backend Deployment

**Platform Options:**
- Railway
- Render
- Fly.io
- DigitalOcean App Platform

**Environment Variables:**
```env
DATABASE_URL=postgresql://user:pass@host:5432/db
JWT_SECRET=<random-secret-key>
JWT_ALGORITHM=RS256
ENVIRONMENT=production
CORS_ORIGINS=https://yourdomain.com
```

**Deployment Steps:**
1. Create account on hosting platform
2. Connect GitHub repository
3. Configure environment variables
4. Set build command: `pip install -r requirements.txt`
5. Set start command: `uvicorn src.main:app --host 0.0.0.0 --port $PORT`
6. Deploy and verify

### Frontend Deployment

**Platform:** Vercel (recommended for Next.js)

**Environment Variables:**
```env
NEXT_PUBLIC_API_URL=https://api.yourdomain.com
```

**Deployment Steps:**
1. Create Vercel account
2. Import GitHub repository
3. Configure build settings (auto-detected for Next.js)
4. Set environment variables
5. Deploy and verify

### Database Setup

**Platform:** Neon Serverless PostgreSQL

**Setup Steps:**
1. Create Neon account
2. Create new project
3. Create database
4. Copy connection string
5. Add to backend environment variables
6. Run migrations: `alembic upgrade head`

### CI/CD Pipeline

**GitHub Actions Workflow:**

```yaml
name: CI/CD

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

jobs:
  backend-test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-python@v4
        with:
          python-version: '3.11'
      - run: pip install -r backend/requirements.txt
      - run: cd backend && pytest
      - run: cd backend && pylint src/
      - run: cd backend && mypy src/

  frontend-test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-node@v3
        with:
          node-version: '20'
      - run: cd frontend && npm install
      - run: cd frontend && npm run lint
      - run: cd frontend && npm run test
      - run: cd frontend && npm run build
```

---

## Appendix

### Glossary

- **JWT**: JSON Web Token - Token-based authentication mechanism
- **ORM**: Object-Relational Mapping - Database abstraction layer
- **CORS**: Cross-Origin Resource Sharing - Security mechanism for cross-domain requests
- **SSR**: Server-Side Rendering - Rendering React on server
- **API**: Application Programming Interface
- **REST**: Representational State Transfer - API architectural style
- **UUID**: Universally Unique Identifier

### References

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Next.js Documentation](https://nextjs.org/docs)
- [SQLModel Documentation](https://sqlmodel.tiangolo.com/)
- [Better Auth Documentation](https://better-auth.com/)
- [Neon PostgreSQL Documentation](https://neon.tech/docs)
- [JWT Introduction](https://jwt.io/introduction)

---

**Document Status**: ✅ Complete
**Next Steps**: Create task.md and plan.md for Phase II implementation
**Author**: Claude Sonnet 4.5
**Date**: 2025-12-12
