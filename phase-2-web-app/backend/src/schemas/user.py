"""
User Pydantic Schemas
Request and response schemas for user-related endpoints
"""
from datetime import datetime
from pydantic import BaseModel, EmailStr, Field, validator


class UserCreate(BaseModel):
    """Schema for creating a new user (registration)"""

    email: EmailStr = Field(..., description="User's email address")
    password: str = Field(
        ...,
        min_length=8,
        max_length=100,
        description="User's password (will be hashed)"
    )
    name: str = Field(
        ...,
        min_length=1,
        max_length=100,
        description="User's display name"
    )

    @validator("email")
    def email_to_lowercase(cls, v):
        """Convert email to lowercase for case-insensitive comparison"""
        return v.lower().strip()

    @validator("name")
    def name_not_empty(cls, v):
        """Ensure name is not just whitespace"""
        if not v.strip():
            raise ValueError("Name cannot be empty")
        return v.strip()

    class Config:
        json_schema_extra = {
            "example": {
                "email": "user@example.com",
                "password": "SecurePassword123!",
                "name": "John Doe"
            }
        }


class UserResponse(BaseModel):
    """Schema for user data in responses (excludes password)"""

    id: int
    email: str
    name: str
    created_at: datetime

    class Config:
        from_attributes = True
        json_schema_extra = {
            "example": {
                "id": 1,
                "email": "user@example.com",
                "name": "John Doe",
                "created_at": "2024-01-15T10:30:00"
            }
        }


class UserInDB(UserResponse):
    """Schema for user data as stored in database (includes password_hash)"""

    password_hash: str

    class Config:
        from_attributes = True


class UserUpdate(BaseModel):
    """Schema for updating user data"""

    name: str | None = Field(None, min_length=1, max_length=100)
    email: EmailStr | None = None

    @validator("email")
    def email_to_lowercase(cls, v):
        """Convert email to lowercase"""
        if v:
            return v.lower().strip()
        return v

    @validator("name")
    def name_not_empty(cls, v):
        """Ensure name is not just whitespace"""
        if v and not v.strip():
            raise ValueError("Name cannot be empty")
        return v.strip() if v else v

    class Config:
        json_schema_extra = {
            "example": {
                "name": "John Smith",
                "email": "john.smith@example.com"
            }
        }
