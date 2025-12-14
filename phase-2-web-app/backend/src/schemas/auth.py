"""
Authentication Pydantic Schemas
Request and response schemas for authentication endpoints
"""
from pydantic import BaseModel, EmailStr, Field, validator

from .user import UserResponse, UserCreate


class SignupRequest(UserCreate):
    """
    Schema for user registration request
    Inherits from UserCreate with same validation rules
    """
    pass


class LoginRequest(BaseModel):
    """Schema for user login request"""

    email: EmailStr = Field(..., description="User's email address")
    password: str = Field(..., description="User's password")

    @validator("email")
    def email_to_lowercase(cls, v):
        """Convert email to lowercase for case-insensitive login"""
        return v.lower().strip()

    class Config:
        json_schema_extra = {
            "example": {
                "email": "user@example.com",
                "password": "SecurePassword123!"
            }
        }


class TokenResponse(BaseModel):
    """Schema for authentication token response"""

    access_token: str = Field(..., description="JWT access token")
    token_type: str = Field(default="bearer", description="Token type")
    user: UserResponse = Field(..., description="Authenticated user data")

    class Config:
        json_schema_extra = {
            "example": {
                "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
                "token_type": "bearer",
                "user": {
                    "id": 1,
                    "email": "user@example.com",
                    "name": "John Doe",
                    "created_at": "2024-01-15T10:30:00"
                }
            }
        }


class LogoutResponse(BaseModel):
    """Schema for logout response"""

    message: str = Field(default="Successfully logged out")

    class Config:
        json_schema_extra = {
            "example": {
                "message": "Successfully logged out"
            }
        }


class PasswordChangeRequest(BaseModel):
    """Schema for password change request"""

    old_password: str = Field(..., description="Current password")
    new_password: str = Field(
        ...,
        min_length=8,
        max_length=100,
        description="New password"
    )

    class Config:
        json_schema_extra = {
            "example": {
                "old_password": "OldPassword123!",
                "new_password": "NewPassword456!"
            }
        }
