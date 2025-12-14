"""
Integration Tests for Authentication Endpoints
Tests signup, login, and logout endpoints (TDD - written before implementation)
"""
import pytest
from httpx import AsyncClient


@pytest.mark.integration
class TestSignupEndpoint:
    """Test POST /api/auth/register endpoint"""

    async def test_signup_success(self, client: AsyncClient, sample_user_data):
        """Test successful user registration"""
        response = await client.post("/api/auth/register", json=sample_user_data)

        assert response.status_code == 201
        data = response.json()

        # Should return user data (without password)
        assert "id" in data
        assert data["email"] == sample_user_data["email"]
        assert data["name"] == sample_user_data["name"]
        assert "password" not in data
        assert "password_hash" not in data
        assert "created_at" in data

    async def test_signup_duplicate_email(self, client: AsyncClient, sample_user_data):
        """Test registration with duplicate email returns 409"""
        # Create first user
        await client.post("/api/auth/register", json=sample_user_data)

        # Try to create second user with same email
        response = await client.post("/api/auth/register", json=sample_user_data)

        assert response.status_code == 409
        data = response.json()
        assert "detail" in data
        assert "email" in data["detail"].lower() or "already" in data["detail"].lower()

    async def test_signup_invalid_email_format(self, client: AsyncClient, sample_user_data):
        """Test registration with invalid email format returns 422"""
        invalid_data = {**sample_user_data, "email": "not-an-email"}
        response = await client.post("/api/auth/register", json=invalid_data)

        assert response.status_code == 422
        data = response.json()
        assert "detail" in data

    async def test_signup_weak_password(self, client: AsyncClient, sample_user_data):
        """Test registration with weak password returns 400"""
        # Password too short
        weak_data = {**sample_user_data, "password": "short"}
        response = await client.post("/api/auth/register", json=weak_data)

        assert response.status_code == 400
        data = response.json()
        assert "detail" in data
        assert "password" in data["detail"].lower()

    async def test_signup_password_no_letter(self, client: AsyncClient, sample_user_data):
        """Test password must contain at least one letter"""
        no_letter_data = {**sample_user_data, "password": "12345678"}
        response = await client.post("/api/auth/register", json=no_letter_data)

        assert response.status_code == 400
        data = response.json()
        assert "password" in data["detail"].lower()
        assert "letter" in data["detail"].lower()

    async def test_signup_password_no_number(self, client: AsyncClient, sample_user_data):
        """Test password must contain at least one number"""
        no_number_data = {**sample_user_data, "password": "OnlyLetters"}
        response = await client.post("/api/auth/register", json=no_number_data)

        assert response.status_code == 400
        data = response.json()
        assert "password" in data["detail"].lower()
        assert "number" in data["detail"].lower()

    async def test_signup_missing_required_fields(self, client: AsyncClient):
        """Test registration with missing required fields returns 422"""
        # Missing password
        response = await client.post(
            "/api/auth/register",
            json={"email": "test@example.com", "name": "Test User"}
        )
        assert response.status_code == 422

        # Missing email
        response = await client.post(
            "/api/auth/register",
            json={"password": "Password123!", "name": "Test User"}
        )
        assert response.status_code == 422

        # Missing name
        response = await client.post(
            "/api/auth/register",
            json={"email": "test@example.com", "password": "Password123!"}
        )
        assert response.status_code == 422

    async def test_signup_empty_name(self, client: AsyncClient, sample_user_data):
        """Test registration with empty name returns 400"""
        empty_name_data = {**sample_user_data, "name": ""}
        response = await client.post("/api/auth/register", json=empty_name_data)

        assert response.status_code in [400, 422]
        data = response.json()
        assert "detail" in data

    async def test_signup_name_too_long(self, client: AsyncClient, sample_user_data):
        """Test registration with name exceeding max length returns 400"""
        long_name_data = {**sample_user_data, "name": "A" * 101}  # Max is 100
        response = await client.post("/api/auth/register", json=long_name_data)

        assert response.status_code in [400, 422]
        data = response.json()
        assert "detail" in data

    async def test_signup_password_is_hashed(self, client: AsyncClient, sample_user_data, test_session):
        """Test that password is hashed in database"""
        from sqlmodel import select
        from src.models.user import User

        response = await client.post("/api/auth/register", json=sample_user_data)
        assert response.status_code == 201

        # Query user from database
        result = await test_session.execute(
            select(User).where(User.email == sample_user_data["email"])
        )
        user = result.scalar_one()

        # Password should be hashed, not plain text
        assert user.password_hash != sample_user_data["password"]
        assert len(user.password_hash) > 50  # Bcrypt hashes are long

    async def test_signup_email_case_insensitive(self, client: AsyncClient, sample_user_data):
        """Test that email comparison is case-insensitive"""
        # Create user with lowercase email
        await client.post("/api/auth/register", json=sample_user_data)

        # Try to create user with uppercase version of same email
        uppercase_data = {
            **sample_user_data,
            "email": sample_user_data["email"].upper()
        }
        response = await client.post("/api/auth/register", json=uppercase_data)

        # Should reject as duplicate (case-insensitive)
        assert response.status_code == 409
