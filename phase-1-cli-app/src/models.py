"""
Data models for the Todo CLI application.

This module contains the core business logic for todos.
"""

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Optional


class TodoStatus(str, Enum):
    """Status of a todo item."""

    PENDING = "pending"
    COMPLETED = "completed"


@dataclass
class Todo:
    """
    Represents a single todo item.

    Attributes:
        id: Unique identifier for the todo
        description: What needs to be done
        status: Current status (pending or completed)
        created_at: When the todo was created
        completed_at: When the todo was marked complete (None if not completed)
    """

    id: int
    description: str
    status: TodoStatus = field(default=TodoStatus.PENDING)
    created_at: datetime = field(default_factory=datetime.now)
    completed_at: Optional[datetime] = field(default=None)

    def __post_init__(self) -> None:
        """Validate todo after initialization."""
        if not self.description or self.description.strip() == "":
            raise ValueError("Description cannot be empty")

        # Ensure description is stripped
        self.description = self.description.strip()

    def mark_complete(self) -> None:
        """Mark this todo as completed."""
        if self.status != TodoStatus.COMPLETED:
            self.status = TodoStatus.COMPLETED
            self.completed_at = datetime.now()

    def update_description(self, new_description: str) -> None:
        """
        Update the todo's description.

        Args:
            new_description: The new description text

        Raises:
            ValueError: If new_description is empty
        """
        if not new_description or new_description.strip() == "":
            raise ValueError("Description cannot be empty")

        self.description = new_description.strip()

    def __str__(self) -> str:
        """String representation of the todo."""
        status_str = "✓" if self.status == TodoStatus.COMPLETED else " "
        return f"[{status_str}] {self.id}. {self.description} ({self.status.value})"


class TodoStore:
    """
    Manages a collection of todos.

    Provides CRUD operations and filtering capabilities.
    """

    def __init__(self) -> None:
        """Initialize an empty todo store."""
        self._todos: dict[int, Todo] = {}
        self._next_id: int = 1

    def add(self, description: str) -> Todo:
        """
        Add a new todo.

        Args:
            description: The todo description

        Returns:
            The newly created Todo

        Raises:
            ValueError: If description is empty
        """
        todo = Todo(id=self._next_id, description=description)
        self._todos[todo.id] = todo
        self._next_id += 1
        return todo

    def get(self, todo_id: int) -> Optional[Todo]:
        """
        Get a todo by ID.

        Args:
            todo_id: The ID of the todo to retrieve

        Returns:
            The Todo if found, None otherwise
        """
        return self._todos.get(todo_id)

    def update(self, todo_id: int, new_description: str) -> bool:
        """
        Update a todo's description.

        Args:
            todo_id: The ID of the todo to update
            new_description: The new description

        Returns:
            True if successful, False if todo not found

        Raises:
            ValueError: If new_description is empty
        """
        todo = self.get(todo_id)
        if todo is None:
            return False

        todo.update_description(new_description)
        return True

    def complete(self, todo_id: int) -> bool:
        """
        Mark a todo as completed.

        Args:
            todo_id: The ID of the todo to complete

        Returns:
            True if successful, False if todo not found
        """
        todo = self.get(todo_id)
        if todo is None:
            return False

        todo.mark_complete()
        return True

    def delete(self, todo_id: int) -> bool:
        """
        Delete a todo.

        Args:
            todo_id: The ID of the todo to delete

        Returns:
            True if successful, False if todo not found
        """
        if todo_id not in self._todos:
            return False

        del self._todos[todo_id]
        return True

    def list_all(self) -> list[Todo]:
        """
        Get all todos.

        Returns:
            List of all todos, ordered by ID
        """
        return sorted(self._todos.values(), key=lambda t: t.id)

    def filter_by_status(self, status: TodoStatus) -> list[Todo]:
        """
        Get todos filtered by status.

        Args:
            status: The status to filter by (PENDING or COMPLETED)

        Returns:
            List of todos with the specified status
        """
        return [todo for todo in self.list_all() if todo.status == status]
