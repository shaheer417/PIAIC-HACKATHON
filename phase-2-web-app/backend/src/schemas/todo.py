"""
Todo Pydantic Schemas
Request and response schemas for todo endpoints
"""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, validator

from ..models.todo import TodoStatus


class TodoCreate(BaseModel):
    """Schema for creating a new todo"""

    description: str = Field(
        ...,
        min_length=1,
        max_length=500,
        description="Todo task description"
    )

    @validator("description")
    def description_not_empty(cls, v):
        """Validate description is not empty or whitespace only"""
        if not v or not v.strip():
            raise ValueError("Description cannot be empty")
        return v.strip()

    class Config:
        json_schema_extra = {
            "example": {
                "description": "Complete project documentation"
            }
        }


class TodoUpdate(BaseModel):
    """Schema for updating an existing todo"""

    description: str = Field(
        ...,
        min_length=1,
        max_length=500,
        description="Updated todo task description"
    )

    @validator("description")
    def description_not_empty(cls, v):
        """Validate description is not empty or whitespace only"""
        if not v or not v.strip():
            raise ValueError("Description cannot be empty")
        return v.strip()

    class Config:
        json_schema_extra = {
            "example": {
                "description": "Updated task description"
            }
        }


class TodoResponse(BaseModel):
    """Schema for todo response"""

    id: int = Field(..., description="Todo ID")
    description: str = Field(..., description="Todo task description")
    status: TodoStatus = Field(..., description="Todo status (pending or completed)")
    user_id: int = Field(..., description="Owner user ID")
    created_at: datetime = Field(..., description="Creation timestamp")
    completed_at: Optional[datetime] = Field(None, description="Completion timestamp (null if not completed)")

    class Config:
        from_attributes = True
        json_schema_extra = {
            "example": {
                "id": 1,
                "description": "Complete project documentation",
                "status": "pending",
                "user_id": 1,
                "created_at": "2024-01-15T10:30:00",
                "completed_at": None
            }
        }


class TodoListResponse(BaseModel):
    """Schema for list of todos with pagination info"""

    todos: list[TodoResponse] = Field(..., description="List of todos")
    total: int = Field(..., description="Total number of todos")
    skip: int = Field(0, description="Number of todos skipped")
    limit: int = Field(100, description="Maximum number of todos returned")

    class Config:
        json_schema_extra = {
            "example": {
                "todos": [
                    {
                        "id": 1,
                        "description": "Complete project documentation",
                        "status": "pending",
                        "user_id": 1,
                        "created_at": "2024-01-15T10:30:00",
                        "completed_at": None
                    }
                ],
                "total": 1,
                "skip": 0,
                "limit": 100
            }
        }
