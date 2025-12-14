"""
User Database Model
SQLModel definition for users table
"""
from datetime import datetime
from typing import Optional, List
from sqlmodel import SQLModel, Field, Relationship


class User(SQLModel, table=True):
    """
    User model for authentication and user management

    Attributes:
        id: Unique user identifier (auto-generated)
        email: User's email address (unique, used for login)
        password_hash: Bcrypt hashed password
        name: User's display name
        created_at: Account creation timestamp
        todos: Relationship to user's todos
    """

    __tablename__ = "users"

    id: Optional[int] = Field(default=None, primary_key=True)
    email: str = Field(
        unique=True,
        index=True,
        max_length=255,
        sa_column_kwargs={"nullable": False}
    )
    password_hash: str = Field(max_length=255)
    name: str = Field(min_length=1, max_length=100)
    created_at: datetime = Field(
        default_factory=datetime.utcnow,
        sa_column_kwargs={"nullable": False}
    )

    # Relationship to todos (will be imported when Todo model is created)
    # todos: List["Todo"] = Relationship(back_populates="user")

    class Config:
        """Pydantic configuration"""
        json_schema_extra = {
            "example": {
                "email": "user@example.com",
                "name": "John Doe",
            }
        }

    def __repr__(self) -> str:
        """String representation of User"""
        return f"<User(id={self.id}, email={self.email}, name={self.name})>"
