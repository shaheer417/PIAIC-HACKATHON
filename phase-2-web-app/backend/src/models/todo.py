"""
Todo Database Model
SQLModel definition for todos table
"""
from datetime import datetime
from typing import Optional
from enum import Enum
from sqlmodel import SQLModel, Field, Relationship


class TodoStatus(str, Enum):
    """Enum for todo status"""
    PENDING = "pending"
    COMPLETED = "completed"


class Todo(SQLModel, table=True):
    """
    Todo model for task management

    Attributes:
        id: Unique todo identifier (auto-generated)
        description: Todo task description/text
        status: Todo status (pending or completed)
        user_id: Owner user ID (foreign key to users)
        created_at: Todo creation timestamp
        completed_at: Todo completion timestamp (null if not completed)
    """

    __tablename__ = "todos"

    id: Optional[int] = Field(default=None, primary_key=True)
    description: str = Field(
        min_length=1,
        max_length=500,
        sa_column_kwargs={"nullable": False}
    )
    status: TodoStatus = Field(
        default=TodoStatus.PENDING,
        sa_column_kwargs={"nullable": False}
    )
    user_id: int = Field(
        foreign_key="users.id",
        index=True,
        sa_column_kwargs={"nullable": False}
    )
    created_at: datetime = Field(
        default_factory=datetime.utcnow,
        sa_column_kwargs={"nullable": False}
    )
    completed_at: Optional[datetime] = Field(
        default=None,
        sa_column_kwargs={"nullable": True}
    )

    # Relationship to user
    # user: "User" = Relationship(back_populates="todos")

    class Config:
        """Pydantic configuration"""
        json_schema_extra = {
            "example": {
                "description": "Complete project documentation",
                "status": "pending",
                "user_id": 1
            }
        }

    def __repr__(self) -> str:
        """String representation of Todo"""
        return f"<Todo(id={self.id}, description={self.description[:30]}, status={self.status})>"
