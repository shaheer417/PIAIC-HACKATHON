"""
Tests for Todo and TodoStore models.

Following TDD: These tests are written BEFORE implementation.
"""

import pytest
from datetime import datetime
from src.models import Todo, TodoStore, TodoStatus


class TestTodo:
    """Test suite for Todo class."""

    def test_todo_creation_with_valid_data(self) -> None:
        """Test creating a todo with valid description."""
        todo = Todo(id=1, description="Buy groceries")

        assert todo.id == 1
        assert todo.description == "Buy groceries"
        assert todo.status == TodoStatus.PENDING
        assert isinstance(todo.created_at, datetime)
        assert todo.completed_at is None

    def test_todo_creation_with_empty_description_raises_error(self) -> None:
        """Test that empty description raises ValueError."""
        with pytest.raises(ValueError, match="Description cannot be empty"):
            Todo(id=1, description="")

    def test_todo_creation_with_whitespace_only_description_raises_error(self) -> None:
        """Test that whitespace-only description raises ValueError."""
        with pytest.raises(ValueError, match="Description cannot be empty"):
            Todo(id=1, description="   ")

    def test_todo_mark_complete(self) -> None:
        """Test marking a todo as complete."""
        todo = Todo(id=1, description="Buy milk")

        todo.mark_complete()

        assert todo.status == TodoStatus.COMPLETED
        assert isinstance(todo.completed_at, datetime)

    def test_todo_mark_complete_is_idempotent(self) -> None:
        """Test that marking complete multiple times is idempotent."""
        todo = Todo(id=1, description="Buy milk")

        todo.mark_complete()
        first_completed_at = todo.completed_at

        # Mark complete again
        todo.mark_complete()

        # Should still be completed with same timestamp
        assert todo.status == TodoStatus.COMPLETED
        assert todo.completed_at == first_completed_at

    def test_todo_update_description(self) -> None:
        """Test updating todo description."""
        todo = Todo(id=1, description="Buy milk")

        todo.update_description("Buy organic milk")

        assert todo.description == "Buy organic milk"

    def test_todo_update_description_with_empty_raises_error(self) -> None:
        """Test that updating to empty description raises ValueError."""
        todo = Todo(id=1, description="Buy milk")

        with pytest.raises(ValueError, match="Description cannot be empty"):
            todo.update_description("")

    def test_todo_string_representation(self) -> None:
        """Test string representation of todo."""
        todo = Todo(id=1, description="Buy milk")

        str_repr = str(todo)

        assert "1" in str_repr
        assert "Buy milk" in str_repr
        assert "pending" in str_repr.lower()


class TestTodoStore:
    """Test suite for TodoStore class."""

    def test_todostore_creation(self) -> None:
        """Test creating an empty TodoStore."""
        store = TodoStore()

        assert len(store.list_all()) == 0
        assert store._next_id == 1

    def test_add_todo(self) -> None:
        """Test adding a new todo."""
        store = TodoStore()

        todo = store.add("Buy groceries")

        assert todo.id == 1
        assert todo.description == "Buy groceries"
        assert todo.status == TodoStatus.PENDING
        assert len(store.list_all()) == 1

    def test_add_multiple_todos_increments_id(self) -> None:
        """Test that adding multiple todos increments IDs."""
        store = TodoStore()

        todo1 = store.add("Task 1")
        todo2 = store.add("Task 2")
        todo3 = store.add("Task 3")

        assert todo1.id == 1
        assert todo2.id == 2
        assert todo3.id == 3
        assert len(store.list_all()) == 3

    def test_add_empty_description_raises_error(self) -> None:
        """Test that adding empty description raises ValueError."""
        store = TodoStore()

        with pytest.raises(ValueError, match="Description cannot be empty"):
            store.add("")

    def test_get_existing_todo(self) -> None:
        """Test retrieving an existing todo by ID."""
        store = TodoStore()
        todo = store.add("Buy milk")

        retrieved = store.get(todo.id)

        assert retrieved is not None
        assert retrieved.id == todo.id
        assert retrieved.description == "Buy milk"

    def test_get_nonexistent_todo_returns_none(self) -> None:
        """Test that getting non-existent todo returns None."""
        store = TodoStore()

        result = store.get(999)

        assert result is None

    def test_update_todo(self) -> None:
        """Test updating a todo's description."""
        store = TodoStore()
        todo = store.add("Buy milk")

        success = store.update(todo.id, "Buy organic milk")

        assert success is True
        updated = store.get(todo.id)
        assert updated is not None
        assert updated.description == "Buy organic milk"

    def test_update_nonexistent_todo_returns_false(self) -> None:
        """Test that updating non-existent todo returns False."""
        store = TodoStore()

        success = store.update(999, "New description")

        assert success is False

    def test_complete_todo(self) -> None:
        """Test marking a todo as complete."""
        store = TodoStore()
        todo = store.add("Buy milk")

        success = store.complete(todo.id)

        assert success is True
        completed_todo = store.get(todo.id)
        assert completed_todo is not None
        assert completed_todo.status == TodoStatus.COMPLETED
        assert completed_todo.completed_at is not None

    def test_complete_nonexistent_todo_returns_false(self) -> None:
        """Test that completing non-existent todo returns False."""
        store = TodoStore()

        success = store.complete(999)

        assert success is False

    def test_delete_todo(self) -> None:
        """Test deleting a todo."""
        store = TodoStore()
        todo = store.add("Buy milk")

        success = store.delete(todo.id)

        assert success is True
        assert store.get(todo.id) is None
        assert len(store.list_all()) == 0

    def test_delete_nonexistent_todo_returns_false(self) -> None:
        """Test that deleting non-existent todo returns False."""
        store = TodoStore()

        success = store.delete(999)

        assert success is False

    def test_list_all_todos(self) -> None:
        """Test listing all todos."""
        store = TodoStore()
        store.add("Task 1")
        store.add("Task 2")
        store.add("Task 3")

        todos = store.list_all()

        assert len(todos) == 3
        assert todos[0].description == "Task 1"
        assert todos[1].description == "Task 2"
        assert todos[2].description == "Task 3"

    def test_filter_by_pending_status(self) -> None:
        """Test filtering todos by pending status."""
        store = TodoStore()
        todo1 = store.add("Task 1")
        todo2 = store.add("Task 2")
        todo3 = store.add("Task 3")

        # Complete one todo
        store.complete(todo2.id)

        pending = store.filter_by_status(TodoStatus.PENDING)

        assert len(pending) == 2
        assert all(t.status == TodoStatus.PENDING for t in pending)
        assert todo1 in pending
        assert todo3 in pending

    def test_filter_by_completed_status(self) -> None:
        """Test filtering todos by completed status."""
        store = TodoStore()
        todo1 = store.add("Task 1")
        todo2 = store.add("Task 2")
        todo3 = store.add("Task 3")

        # Complete two todos
        store.complete(todo1.id)
        store.complete(todo3.id)

        completed = store.filter_by_status(TodoStatus.COMPLETED)

        assert len(completed) == 2
        assert all(t.status == TodoStatus.COMPLETED for t in completed)
        assert todo1 in completed
        assert todo3 in completed

    def test_id_not_reused_after_deletion(self) -> None:
        """Test that IDs are not reused after deletion."""
        store = TodoStore()

        todo1 = store.add("Task 1")
        store.delete(todo1.id)
        todo2 = store.add("Task 2")

        # New todo should get ID 2, not reuse ID 1
        assert todo2.id == 2
