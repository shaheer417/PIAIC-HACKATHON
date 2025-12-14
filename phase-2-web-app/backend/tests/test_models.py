"""
Unit Tests for Database Models
Tests User and Todo models (TDD - written before implementation)
"""
import pytest
from datetime import datetime
from sqlmodel import select

from src.models.user import User
from src.core.security import hash_password, verify_password


@pytest.mark.unit
class TestUserModel:
    """Test User model functionality"""

    async def test_user_creation(self, test_session):
        """Test creating a user with valid data"""
        user = User(
            email="test@example.com",
            password_hash=hash_password("TestPassword123!"),
            name="Test User"
        )
        test_session.add(user)
        await test_session.commit()
        await test_session.refresh(user)

        assert user.id is not None
        assert user.email == "test@example.com"
        assert user.name == "Test User"
        assert user.password_hash != "TestPassword123!"  # Should be hashed
        assert user.created_at is not None
        assert isinstance(user.created_at, datetime)

    async def test_user_email_unique(self, test_session):
        """Test that email must be unique"""
        # Create first user
        user1 = User(
            email="duplicate@example.com",
            password_hash=hash_password("Password123!"),
            name="User One"
        )
        test_session.add(user1)
        await test_session.commit()

        # Try to create second user with same email
        user2 = User(
            email="duplicate@example.com",
            password_hash=hash_password("Password456!"),
            name="User Two"
        )
        test_session.add(user2)

        # Should raise IntegrityError due to unique constraint
        with pytest.raises(Exception):  # SQLAlchemy IntegrityError
            await test_session.commit()

    async def test_user_email_validation(self):
        """Test email format validation"""
        # Valid emails should not raise errors
        valid_user = User(
            email="valid@example.com",
            password_hash=hash_password("Password123!"),
            name="Valid User"
        )
        assert valid_user.email == "valid@example.com"

        # Invalid emails should be caught by Pydantic validation
        # (This will be enforced by User schema in create endpoint)

    async def test_password_hashing(self):
        """Test that passwords are properly hashed"""
        plain_password = "SecurePassword123!"
        password_hash = hash_password(plain_password)

        user = User(
            email="hash@example.com",
            password_hash=password_hash,
            name="Hash User"
        )

        # Password hash should be different from plain password
        assert user.password_hash != plain_password
        assert len(user.password_hash) > 50  # Bcrypt hashes are long

        # Should be able to verify password
        assert verify_password(plain_password, user.password_hash)
        assert not verify_password("WrongPassword", user.password_hash)

    async def test_user_name_length(self):
        """Test name field length constraints"""
        # Valid name
        user = User(
            email="name@example.com",
            password_hash=hash_password("Password123!"),
            name="A" * 100  # Max length is 100
        )
        assert len(user.name) == 100

        # Name too long (101 chars) should be validated by schema
        # (This will be enforced by User schema in create endpoint)

    async def test_user_query_by_email(self, test_session):
        """Test querying user by email"""
        # Create user
        user = User(
            email="query@example.com",
            password_hash=hash_password("Password123!"),
            name="Query User"
        )
        test_session.add(user)
        await test_session.commit()

        # Query by email
        result = await test_session.execute(
            select(User).where(User.email == "query@example.com")
        )
        found_user = result.scalar_one_or_none()

        assert found_user is not None
        assert found_user.email == "query@example.com"
        assert found_user.name == "Query User"

    async def test_user_query_nonexistent_email(self, test_session):
        """Test querying for non-existent email returns None"""
        result = await test_session.execute(
            select(User).where(User.email == "nonexistent@example.com")
        )
        found_user = result.scalar_one_or_none()

        assert found_user is None

    async def test_user_created_at_auto_set(self, test_session):
        """Test that created_at is automatically set"""
        user = User(
            email="timestamp@example.com",
            password_hash=hash_password("Password123!"),
            name="Timestamp User"
        )
        # Don't set created_at manually
        test_session.add(user)
        await test_session.commit()
        await test_session.refresh(user)

        # Should be set automatically
        assert user.created_at is not None
        assert isinstance(user.created_at, datetime)
        # Should be recent (within last minute)
        time_diff = datetime.utcnow() - user.created_at
        assert time_diff.total_seconds() < 60
