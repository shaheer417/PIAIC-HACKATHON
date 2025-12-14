"""
Authentication Service
Business logic for user authentication and registration
"""
from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlmodel import select
from fastapi import HTTPException, status

from ..models.user import User
from ..schemas.user import UserCreate
from ..schemas.auth import LoginRequest
from ..core.security import (
    hash_password,
    verify_password,
    create_access_token,
    validate_password_strength,
)


async def get_user_by_email(session: AsyncSession, email: str) -> Optional[User]:
    """
    Get user by email address

    Args:
        session: Database session
        email: User's email address (case-insensitive)

    Returns:
        User object if found, None otherwise
    """
    # Email comparison is case-insensitive
    email = email.lower().strip()

    result = await session.execute(
        select(User).where(User.email == email)
    )
    return result.scalar_one_or_none()


async def register_user(session: AsyncSession, user_data: UserCreate) -> User:
    """
    Register a new user

    Args:
        session: Database session
        user_data: User registration data

    Returns:
        Created user object

    Raises:
        HTTPException 400: If password is weak
        HTTPException 409: If email already exists
    """
    # Validate password strength
    is_valid, error_message = validate_password_strength(user_data.password)
    if not is_valid:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=error_message
        )

    # Check if email already exists (case-insensitive)
    existing_user = await get_user_by_email(session, user_data.email)
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already registered"
        )

    # Hash password
    password_hash = hash_password(user_data.password)

    # Create user
    user = User(
        email=user_data.email.lower().strip(),
        password_hash=password_hash,
        name=user_data.name.strip()
    )

    session.add(user)
    await session.commit()
    await session.refresh(user)

    return user


async def authenticate_user(
    session: AsyncSession,
    login_data: LoginRequest
) -> Optional[User]:
    """
    Authenticate user with email and password

    Args:
        session: Database session
        login_data: Login credentials

    Returns:
        User object if authentication successful, None otherwise
    """
    # Get user by email
    user = await get_user_by_email(session, login_data.email)
    if not user:
        return None

    # Verify password
    if not verify_password(login_data.password, user.password_hash):
        return None

    return user


async def create_user_token(user: User) -> str:
    """
    Create JWT access token for user

    Args:
        user: User object

    Returns:
        JWT access token string
    """
    # Create token with user ID as subject
    token_data = {"sub": str(user.id)}
    access_token = create_access_token(token_data)

    return access_token


async def get_user_by_id(session: AsyncSession, user_id: int) -> Optional[User]:
    """
    Get user by ID

    Args:
        session: Database session
        user_id: User's ID

    Returns:
        User object if found, None otherwise
    """
    result = await session.execute(
        select(User).where(User.id == user_id)
    )
    return result.scalar_one_or_none()
