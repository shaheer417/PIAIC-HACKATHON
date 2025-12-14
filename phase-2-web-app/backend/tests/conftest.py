"""
Pytest Configuration and Test Fixtures
Provides reusable test fixtures for database, API client, and test data
"""
import asyncio
from typing import AsyncGenerator, Generator
import pytest
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from sqlmodel import SQLModel

from src.core.config import settings
from src.core.database import get_session
from src.main import app

# Will be imported from models in Phase 3
# from src.models.user import User
# from src.core.security import hash_password, create_access_token


# Test database URL (use in-memory SQLite for fast tests)
TEST_DATABASE_URL = "sqlite+aiosqlite:///:memory:"


@pytest.fixture(scope="session")
def event_loop() -> Generator:
    """
    Create event loop for async tests

    This fixture is needed to support async test functions across the entire test session.
    """
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()


@pytest.fixture(scope="function")
async def test_engine():
    """
    Create test database engine

    Uses in-memory SQLite for fast, isolated tests.
    Each test function gets a fresh database.
    """
    engine = create_async_engine(
        TEST_DATABASE_URL,
        echo=False,
        future=True,
    )

    # Create all tables
    async with engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.create_all)

    yield engine

    # Drop all tables
    async with engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.drop_all)

    await engine.dispose()


@pytest.fixture(scope="function")
async def test_session(test_engine) -> AsyncGenerator[AsyncSession, None]:
    """
    Create test database session

    Provides a database session for tests.
    Automatically rolls back changes after each test.

    Usage:
        async def test_something(test_session):
            # Use test_session for database operations
            result = await test_session.execute(select(User))
    """
    async_session_maker = async_sessionmaker(
        test_engine,
        class_=AsyncSession,
        expire_on_commit=False,
    )

    async with async_session_maker() as session:
        yield session
        await session.rollback()


@pytest.fixture(scope="function")
async def client(test_session: AsyncSession) -> AsyncGenerator[AsyncClient, None]:
    """
    Create test API client

    Provides an HTTP client for testing FastAPI endpoints.
    Automatically injects test database session.

    Usage:
        async def test_endpoint(client):
            response = await client.get("/health")
            assert response.status_code == 200
    """

    # Override get_session dependency to use test session
    async def override_get_session() -> AsyncGenerator[AsyncSession, None]:
        yield test_session

    app.dependency_overrides[get_session] = override_get_session

    # Create async HTTP client
    async with AsyncClient(app=app, base_url="http://test") as ac:
        yield ac

    # Clean up dependency override
    app.dependency_overrides.clear()


# These fixtures will be implemented in Phase 3 when User model is created
#
# @pytest.fixture
# async def test_user(test_session: AsyncSession):
#     """
#     Create test user in database
#
#     Returns:
#         User: Test user object
#     """
#     user = User(
#         email="test@example.com",
#         password_hash=hash_password("TestPassword123!"),
#         name="Test User"
#     )
#     test_session.add(user)
#     await test_session.commit()
#     await test_session.refresh(user)
#     return user
#
#
# @pytest.fixture
# def auth_token(test_user):
#     """
#     Create authentication token for test user
#
#     Returns:
#         str: JWT token for test user
#     """
#     return create_access_token({"sub": str(test_user.id)})
#
#
# @pytest.fixture
# async def authenticated_client(
#     client: AsyncClient,
#     auth_token: str
# ) -> AsyncClient:
#     """
#     Create authenticated test client
#
#     Returns:
#         AsyncClient: Client with authentication headers
#
#     Usage:
#         async def test_protected_endpoint(authenticated_client):
#             response = await authenticated_client.get("/api/todos")
#             assert response.status_code == 200
#     """
#     client.headers = {
#         **client.headers,
#         "Authorization": f"Bearer {auth_token}"
#     }
#     return client


# Utility fixtures

@pytest.fixture
def sample_todo_data():
    """
    Sample todo data for testing

    Returns:
        dict: Todo creation payload
    """
    return {
        "text": "Test todo item",
    }


@pytest.fixture
def sample_user_data():
    """
    Sample user registration data for testing

    Returns:
        dict: User registration payload
    """
    return {
        "email": "newuser@example.com",
        "password": "SecurePassword123!",
        "name": "New User"
    }


@pytest.fixture
def sample_login_data():
    """
    Sample login data for testing

    Returns:
        dict: Login credentials
    """
    return {
        "email": "test@example.com",
        "password": "TestPassword123!"
    }
