# Phase 2 Todo App - Backend

FastAPI backend with PostgreSQL, SQLModel ORM, and JWT authentication.

## Tech Stack

- **Framework**: FastAPI 0.104+
- **ORM**: SQLModel 0.0.14+
- **Database**: PostgreSQL 15+ (Neon Serverless in production)
- **Authentication**: JWT with python-jose
- **Password Hashing**: passlib with bcrypt
- **Migrations**: Alembic
- **Testing**: pytest + httpx + pytest-asyncio
- **Code Quality**: black + pylint + mypy

## Project Structure

```
backend/
├── src/
│   ├── __init__.py
│   ├── main.py              # FastAPI application entry point
│   ├── core/
│   │   ├── config.py        # Settings and configuration
│   │   ├── database.py      # Database connection and session
│   │   └── security.py      # Password hashing, JWT utilities
│   ├── models/
│   │   ├── user.py          # User SQLModel
│   │   └── todo.py          # Todo SQLModel
│   ├── schemas/
│   │   ├── user.py          # User Pydantic schemas
│   │   └── todo.py          # Todo Pydantic schemas
│   ├── services/
│   │   ├── user_service.py  # User business logic
│   │   └── todo_service.py  # Todo business logic
│   ├── api/
│   │   ├── auth.py          # Authentication endpoints
│   │   └── todos.py         # Todo CRUD endpoints
│   └── middleware/
│       └── auth.py          # JWT authentication middleware
│
├── tests/
│   ├── unit/               # Unit tests for services
│   ├── integration/        # Integration tests for API
│   └── contract/           # API contract tests
│
├── alembic/
│   ├── versions/           # Database migration files
│   └── env.py              # Alembic configuration
│
├── requirements.txt        # Python dependencies
├── pyproject.toml          # Project configuration
├── pytest.ini              # pytest configuration
├── .pylintrc               # pylint configuration
├── .env.example            # Environment variables template
└── Dockerfile              # Docker image definition
```

## Setup

### Local Development (without Docker)

**Note**: On Windows, using Docker is recommended due to native dependencies (PostgreSQL drivers). If you encounter issues installing `psycopg`, please use the Docker setup instead.

1. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

4. **Run database migrations**
   ```bash
   alembic upgrade head
   ```

5. **Start the server**
   ```bash
   uvicorn src.main:app --reload
   ```

### Docker Development (Recommended)

```bash
# From project root
docker-compose up
```

## API Endpoints

### Authentication

#### Register User
```http
POST /api/auth/register
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "SecurePass123!",
  "name": "John Doe"
}

Response 201:
{
  "id": 1,
  "email": "user@example.com",
  "name": "John Doe",
  "created_at": "2024-01-15T10:30:00"
}
```

#### Login
```http
POST /api/auth/login
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "SecurePass123!"
}

Response 200:
{
  "access_token": "eyJhbGciOiJIUzI1NiIs...",
  "token_type": "bearer",
  "user": {
    "id": 1,
    "email": "user@example.com",
    "name": "John Doe"
  }
}
```

#### Logout
```http
POST /api/auth/logout
Authorization: Bearer {token}

Response 200:
{
  "message": "Successfully logged out"
}
```

#### Get Current User
```http
GET /api/auth/me
Authorization: Bearer {token}

Response 200:
{
  "id": 1,
  "email": "user@example.com",
  "name": "John Doe",
  "created_at": "2024-01-15T10:30:00"
}
```

### Todos

#### List Todos
```http
GET /api/todos?status=pending&skip=0&limit=100
Authorization: Bearer {token}

Response 200:
[
  {
    "id": 1,
    "text": "Complete project documentation",
    "status": "pending",
    "created_at": "2024-01-15T10:30:00",
    "completed_at": null,
    "user_id": 1
  }
]
```

#### Create Todo
```http
POST /api/todos
Authorization: Bearer {token}
Content-Type: application/json

{
  "text": "Write API documentation"
}

Response 201:
{
  "id": 2,
  "text": "Write API documentation",
  "status": "pending",
  "created_at": "2024-01-15T11:00:00",
  "completed_at": null,
  "user_id": 1
}
```

#### Get Todo
```http
GET /api/todos/1
Authorization: Bearer {token}

Response 200:
{
  "id": 1,
  "text": "Complete project documentation",
  "status": "pending",
  "created_at": "2024-01-15T10:30:00",
  "completed_at": null,
  "user_id": 1
}
```

#### Update Todo
```http
PUT /api/todos/1
Authorization: Bearer {token}
Content-Type: application/json

{
  "text": "Complete comprehensive project documentation"
}

Response 200:
{
  "id": 1,
  "text": "Complete comprehensive project documentation",
  "status": "pending",
  "created_at": "2024-01-15T10:30:00",
  "completed_at": null,
  "user_id": 1
}
```

#### Complete Todo
```http
POST /api/todos/1/complete
Authorization: Bearer {token}

Response 200:
{
  "id": 1,
  "text": "Complete project documentation",
  "status": "completed",
  "created_at": "2024-01-15T10:30:00",
  "completed_at": "2024-01-15T15:30:00",
  "user_id": 1
}
```

#### Delete Todo
```http
DELETE /api/todos/1
Authorization: Bearer {token}

Response 204: No Content
```

## Database Models

### User Model

```python
class User(SQLModel, table=True):
    __tablename__ = "users"

    id: int | None = Field(default=None, primary_key=True)
    email: str = Field(unique=True, index=True, max_length=255)
    password_hash: str = Field(max_length=255)
    name: str = Field(max_length=100)
    created_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationships
    todos: list["Todo"] = Relationship(back_populates="user")
```

### Todo Model

```python
class Todo(SQLModel, table=True):
    __tablename__ = "todos"

    id: int | None = Field(default=None, primary_key=True)
    text: str = Field(min_length=1, max_length=500)
    status: str = Field(default="pending")  # pending | completed
    created_at: datetime = Field(default_factory=datetime.utcnow)
    completed_at: datetime | None = Field(default=None)
    user_id: int = Field(foreign_key="users.id", index=True)

    # Relationships
    user: User = Relationship(back_populates="todos")
```

## Testing

### Run All Tests

```bash
pytest
```

### Run with Coverage

```bash
pytest --cov
```

### Run Specific Test Types

```bash
# Unit tests only
pytest -m unit

# Integration tests only
pytest -m integration

# Contract tests only
pytest -m contract
```

### Test Structure

- **Unit Tests** (`tests/unit/`): Test individual functions and services in isolation
- **Integration Tests** (`tests/integration/`): Test API endpoints with database
- **Contract Tests** (`tests/contract/`): Verify API request/response schemas

### Writing Tests

```python
# Example unit test
@pytest.mark.unit
async def test_create_todo():
    """Test todo creation service"""
    todo = await TodoService.create(user_id=1, text="Test todo")
    assert todo.text == "Test todo"
    assert todo.status == "pending"

# Example integration test
@pytest.mark.integration
async def test_create_todo_endpoint(client, auth_token):
    """Test POST /api/todos endpoint"""
    response = await client.post(
        "/api/todos",
        json={"text": "Test todo"},
        headers={"Authorization": f"Bearer {auth_token}"}
    )
    assert response.status_code == 201
    data = response.json()
    assert data["text"] == "Test todo"
```

## Code Quality

### Format Code

```bash
black src tests
```

### Lint Code

```bash
pylint src
```

### Type Check

```bash
mypy src
```

### Pre-commit Checks

```bash
# Run all quality checks
black src tests && pylint src && mypy src && pytest
```

## Database Migrations

### Create Migration

```bash
alembic revision --autogenerate -m "Description of changes"
```

### Apply Migrations

```bash
alembic upgrade head
```

### Rollback Migration

```bash
alembic downgrade -1
```

### View Migration History

```bash
alembic history
```

## Environment Variables

```bash
# Database
DATABASE_URL=postgresql://user:password@localhost:5432/todoapp_dev

# JWT Configuration
JWT_SECRET=your-super-secret-jwt-key-change-in-production
JWT_ALGORITHM=HS256
JWT_EXPIRATION_HOURS=24

# Application
ENVIRONMENT=development  # development | production
LOG_LEVEL=INFO

# CORS
CORS_ORIGINS=http://localhost:3000,http://127.0.0.1:3000
```

## Security Best Practices

1. **Password Security**
   - Bcrypt hashing with cost factor 12
   - Minimum 8 characters, complexity requirements enforced
   - Password never stored in plain text or logs

2. **JWT Security**
   - Short expiration time (24 hours default)
   - Secure secret key (256+ bits entropy)
   - RS256 algorithm in production
   - Token validation on every request

3. **Database Security**
   - SQL injection prevention via ORM
   - Connection string in environment variables
   - SSL/TLS for production database connections

4. **API Security**
   - CORS restricted to trusted origins
   - Rate limiting (future enhancement)
   - Input validation on all endpoints
   - Error messages don't leak sensitive info

## Performance Optimization

1. **Database**
   - Indexes on frequently queried columns (email, user_id)
   - Connection pooling
   - Query optimization with SQLModel select()

2. **API**
   - Async/await for I/O operations
   - Response caching (future enhancement)
   - Pagination for list endpoints

3. **Monitoring**
   - Health check endpoint (`/health`)
   - Logging with structured format
   - Metrics collection (future enhancement)

## Troubleshooting

### Database Connection Issues

```bash
# Check PostgreSQL is running
docker ps | grep postgres

# Check connection string
echo $DATABASE_URL

# Test connection
psql $DATABASE_URL
```

### Import Errors

```bash
# Ensure virtual environment is activated
which python  # Should point to venv/bin/python

# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

### Migration Issues

```bash
# Check current migration state
alembic current

# Reset database (CAUTION: destroys data)
alembic downgrade base
alembic upgrade head
```

## Production Deployment

### Railway

1. Create new project on Railway
2. Add PostgreSQL database addon
3. Set environment variables
4. Deploy from GitHub repository
5. Run migrations: `railway run alembic upgrade head`

### Render

1. Create new Web Service
2. Connect GitHub repository
3. Set build command: `pip install -r requirements.txt`
4. Set start command: `uvicorn src.main:app --host 0.0.0.0 --port $PORT`
5. Add PostgreSQL database
6. Set environment variables
7. Deploy

## API Documentation

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **OpenAPI JSON**: http://localhost:8000/openapi.json

## Contributing

1. Follow PEP 8 style guide (enforced by black)
2. Write type hints for all functions
3. Write tests for new features (TDD preferred)
4. Ensure >80% test coverage
5. Run quality checks before committing

## License

MIT License

---

**Phase 2 Backend - Built with FastAPI**
