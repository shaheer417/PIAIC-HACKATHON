"""
Authentication API Endpoints
FastAPI router for user authentication (signup, login, logout)
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from ..core.database import get_session
from ..schemas.auth import SignupRequest, LoginRequest, TokenResponse, LogoutResponse
from ..schemas.user import UserResponse
from ..services import auth_service
from ..middleware.auth_middleware import get_current_user
from ..models.user import User


router = APIRouter()


@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Register new user",
    description="Create a new user account with email and password",
    responses={
        201: {
            "description": "User successfully created",
            "model": UserResponse
        },
        400: {
            "description": "Invalid password (too weak)",
            "content": {
                "application/json": {
                    "example": {"detail": "Password must be at least 8 characters long"}
                }
            }
        },
        409: {
            "description": "Email already registered",
            "content": {
                "application/json": {
                    "example": {"detail": "Email already registered"}
                }
            }
        },
        422: {
            "description": "Validation error (invalid email format, missing fields, etc.)",
        }
    }
)
async def register(
    user_data: SignupRequest,
    session: AsyncSession = Depends(get_session)
) -> UserResponse:
    """
    Register a new user account

    - **email**: Valid email address (case-insensitive, unique)
    - **password**: Password (min 8 chars, must contain letter and number)
    - **name**: User's display name (1-100 characters)

    Returns created user data (excluding password)
    """
    # Register user (includes validation and duplicate check)
    user = await auth_service.register_user(session, user_data)

    # Return user response (Pydantic automatically excludes password_hash)
    return UserResponse.from_orm(user)


@router.post(
    "/login",
    response_model=TokenResponse,
    status_code=status.HTTP_200_OK,
    summary="User login",
    description="Authenticate user with email and password, returns JWT token",
    responses={
        200: {
            "description": "Login successful",
            "model": TokenResponse
        },
        401: {
            "description": "Invalid credentials",
            "content": {
                "application/json": {
                    "example": {"detail": "Invalid email or password"}
                }
            }
        },
        422: {
            "description": "Validation error (invalid email format, missing fields, etc.)",
        }
    }
)
async def login(
    login_data: LoginRequest,
    session: AsyncSession = Depends(get_session)
) -> TokenResponse:
    """
    Authenticate user and return JWT access token

    - **email**: User's registered email address
    - **password**: User's password

    Returns JWT token for authenticated requests
    """
    # Authenticate user
    user = await auth_service.authenticate_user(session, login_data)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Create access token
    access_token = await auth_service.create_user_token(user)

    return TokenResponse(
        access_token=access_token,
        token_type="bearer",
        user=UserResponse.from_orm(user)
    )


# Logout endpoint will be implemented in Phase 5 (US-203)
# @router.post("/logout", response_model=LogoutResponse)
# async def logout() -> LogoutResponse:
#     """Logout user (client-side token removal)"""
#     pass


@router.get(
    "/me",
    response_model=UserResponse,
    status_code=status.HTTP_200_OK,
    summary="Get current user",
    description="Get currently authenticated user's profile information",
    responses={
        200: {
            "description": "User profile retrieved successfully",
            "model": UserResponse
        },
        401: {
            "description": "Not authenticated or invalid token",
            "content": {
                "application/json": {
                    "example": {"detail": "Could not validate credentials"}
                }
            }
        }
    }
)
async def get_me(
    user: User = Depends(get_current_user)
) -> UserResponse:
    """
    Get current authenticated user's profile

    Requires valid JWT token in Authorization header:
    `Authorization: Bearer <token>`

    Returns user profile information
    """
    return UserResponse.from_orm(user)
