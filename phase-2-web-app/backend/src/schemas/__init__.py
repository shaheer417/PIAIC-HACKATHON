"""
Base Pydantic Schemas
Common schemas for API responses, errors, and pagination
"""
from typing import Optional, Generic, TypeVar, List
from pydantic import BaseModel, Field


# Error Response Schemas

class ErrorDetail(BaseModel):
    """Single error detail"""

    field: Optional[str] = Field(None, description="Field that caused the error")
    message: str = Field(..., description="Error message")
    code: Optional[str] = Field(None, description="Error code for programmatic handling")


class ErrorResponse(BaseModel):
    """Standard error response"""

    detail: str = Field(..., description="Human-readable error message")
    errors: Optional[List[ErrorDetail]] = Field(None, description="Detailed validation errors")

    class Config:
        json_schema_extra = {
            "example": {
                "detail": "Validation error",
                "errors": [
                    {
                        "field": "email",
                        "message": "Invalid email format",
                        "code": "invalid_email"
                    }
                ]
            }
        }


class ValidationErrorResponse(ErrorResponse):
    """Validation error response (422)"""

    class Config:
        json_schema_extra = {
            "example": {
                "detail": "Request validation failed",
                "errors": [
                    {
                        "field": "password",
                        "message": "Password must be at least 8 characters",
                        "code": "password_too_short"
                    }
                ]
            }
        }


# Success Response Schemas

class SuccessResponse(BaseModel):
    """Generic success response"""

    message: str = Field(..., description="Success message")
    data: Optional[dict] = Field(None, description="Optional response data")


# Pagination Schemas

T = TypeVar('T')


class PaginatedResponse(BaseModel, Generic[T]):
    """Paginated list response"""

    items: List[T] = Field(..., description="List of items")
    total: int = Field(..., description="Total number of items")
    skip: int = Field(0, description="Number of items skipped")
    limit: int = Field(..., description="Maximum number of items returned")
    has_more: bool = Field(..., description="Whether there are more items")

    @classmethod
    def create(cls, items: List[T], total: int, skip: int, limit: int):
        """Factory method to create paginated response"""
        return cls(
            items=items,
            total=total,
            skip=skip,
            limit=limit,
            has_more=(skip + len(items)) < total
        )


class PaginationParams(BaseModel):
    """Query parameters for pagination"""

    skip: int = Field(0, ge=0, description="Number of items to skip")
    limit: int = Field(100, ge=1, le=1000, description="Maximum number of items to return")


# Health Check Schema

class HealthCheckResponse(BaseModel):
    """Health check response"""

    status: str = Field(..., description="Service status")
    version: str = Field(..., description="API version")
    environment: str = Field(..., description="Environment name")


# Token Schemas (will be extended in Phase 3)

class TokenPayload(BaseModel):
    """JWT token payload"""

    sub: str = Field(..., description="Subject (user ID)")
    exp: int = Field(..., description="Expiration time (Unix timestamp)")


# Export all schemas
__all__ = [
    "ErrorDetail",
    "ErrorResponse",
    "ValidationErrorResponse",
    "SuccessResponse",
    "PaginatedResponse",
    "PaginationParams",
    "HealthCheckResponse",
    "TokenPayload",
]
