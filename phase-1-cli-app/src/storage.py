"""
Storage layer for persisting todos to JSON files.

This module handles saving and loading todo data from disk.
"""

import json
from pathlib import Path
from typing import Any
from datetime import datetime
from src.models import TodoStore, Todo, TodoStatus


class JsonStorage:
    """
    Handles JSON file storage for todos.

    Provides atomic writes and automatic backup of corrupted files.
    """

    def __init__(self, filepath: str) -> None:
        """
        Initialize JSON storage.

        Args:
            filepath: Path to the JSON data file
        """
        self.filepath = Path(filepath)

        # Try to ensure parent directory exists and create empty file
        try:
            self.filepath.parent.mkdir(parents=True, exist_ok=True)

            # Create empty file if doesn't exist
            if not self.filepath.exists():
                self._create_empty_file()
        except (PermissionError, OSError):
            # If we can't create directories, we'll fail later during save/load
            pass

    def _create_empty_file(self) -> None:
        """Create an empty todo store file."""
        initial_data = {"next_id": 1, "todos": []}
        with open(self.filepath, "w", encoding="utf-8") as f:
            json.dump(initial_data, f, indent=2)

    def save(self, store: TodoStore) -> None:
        """
        Save todo store to JSON file atomically.

        Args:
            store: The TodoStore to save

        Raises:
            IOError: If file cannot be written
        """
        # Serialize store to dict
        # pylint: disable=protected-access
        data = {
            "next_id": store._next_id,
            "todos": [self._serialize_todo(todo) for todo in store.list_all()],
        }

        # Ensure parent directory exists
        try:
            self.filepath.parent.mkdir(parents=True, exist_ok=True)
        except (PermissionError, OSError) as e:
            raise IOError(f"Cannot create directory: {e}") from e

        # Atomic write: write to temp file first, then rename
        temp_file = self.filepath.with_suffix(".tmp")

        try:
            with open(temp_file, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2, ensure_ascii=False)

            # Atomic replace
            temp_file.replace(self.filepath)

        except Exception as e:
            # Clean up temp file on error
            if temp_file.exists():
                temp_file.unlink()
            raise IOError(f"Failed to save todos: {e}") from e

    def load(self) -> TodoStore:
        """
        Load todo store from JSON file.

        Returns:
            TodoStore with loaded data, or empty store if file missing/corrupted

        If file is corrupted, it will be backed up and a new empty store created.
        """
        # Handle missing file
        if not self.filepath.exists():
            self._create_empty_file()
            return TodoStore()

        try:
            with open(self.filepath, "r", encoding="utf-8") as f:
                data = json.load(f)

            # Create store and populate
            # pylint: disable=protected-access
            store = TodoStore()
            store._next_id = data.get("next_id", 1)

            for todo_data in data.get("todos", []):
                todo = self._deserialize_todo(todo_data)
                store._todos[todo.id] = todo

            return store

        except (json.JSONDecodeError, KeyError, ValueError):
            # File is corrupted - back it up
            backup_path = self.filepath.with_suffix(f"{self.filepath.suffix}.backup")
            if self.filepath.exists():
                self.filepath.rename(backup_path)

            # Create new empty file
            self._create_empty_file()

            return TodoStore()

    def _serialize_todo(self, todo: Todo) -> dict[str, Any]:
        """
        Convert Todo to dictionary for JSON serialization.

        Args:
            todo: The Todo to serialize

        Returns:
            Dictionary representation
        """
        return {
            "id": todo.id,
            "description": todo.description,
            "status": todo.status.value,
            "created_at": todo.created_at.isoformat(),
            "completed_at": todo.completed_at.isoformat() if todo.completed_at else None,
        }

    def _deserialize_todo(self, data: dict[str, Any]) -> Todo:
        """
        Convert dictionary to Todo object.

        Args:
            data: Dictionary with todo data

        Returns:
            Todo object
        """
        # Parse dates
        created_at = datetime.fromisoformat(data["created_at"])
        completed_at = (
            datetime.fromisoformat(data["completed_at"]) if data.get("completed_at") else None
        )

        # Create todo
        todo = Todo(
            id=data["id"],
            description=data["description"],
            status=TodoStatus(data["status"]),
            created_at=created_at,
            completed_at=completed_at,
        )

        return todo
