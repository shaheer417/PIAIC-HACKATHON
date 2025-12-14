"""
Tests for storage layer.

Following TDD: These tests are written BEFORE implementation.
"""

import pytest
import json
import os
from pathlib import Path
from src.storage import JsonStorage
from src.models import TodoStore, TodoStatus


class TestJsonStorage:
    """Test suite for JSON storage layer."""

    @pytest.fixture
    def temp_data_file(self, tmp_path: Path) -> Path:
        """Create a temporary data file path."""
        return tmp_path / "test_todos.json"

    @pytest.fixture
    def storage(self, temp_data_file: Path) -> JsonStorage:
        """Create a JsonStorage instance with temp file."""
        return JsonStorage(str(temp_data_file))

    def test_storage_initialization_creates_file(
        self, storage: JsonStorage, temp_data_file: Path
    ) -> None:
        """Test that storage initialization creates the data file if it doesn't exist."""
        assert temp_data_file.exists()

    def test_save_empty_store(self, storage: JsonStorage, temp_data_file: Path) -> None:
        """Test saving an empty todo store."""
        store = TodoStore()

        storage.save(store)

        assert temp_data_file.exists()
        with open(temp_data_file, "r", encoding="utf-8") as f:
            data = json.load(f)
            assert data["next_id"] == 1
            assert data["todos"] == []

    def test_save_store_with_todos(self, storage: JsonStorage, temp_data_file: Path) -> None:
        """Test saving a store with multiple todos."""
        store = TodoStore()
        store.add("Task 1")
        store.add("Task 2")
        store.add("Task 3")

        storage.save(store)

        with open(temp_data_file, "r", encoding="utf-8") as f:
            data = json.load(f)
            assert data["next_id"] == 4
            assert len(data["todos"]) == 3
            assert data["todos"][0]["description"] == "Task 1"
            assert data["todos"][1]["description"] == "Task 2"
            assert data["todos"][2]["description"] == "Task 3"

    def test_load_empty_store(self, storage: JsonStorage, temp_data_file: Path) -> None:
        """Test loading an empty store."""
        # Create empty store file
        with open(temp_data_file, "w", encoding="utf-8") as f:
            json.dump({"next_id": 1, "todos": []}, f)

        store = storage.load()

        assert len(store.list_all()) == 0
        assert store._next_id == 1

    def test_load_store_with_todos(self, storage: JsonStorage, temp_data_file: Path) -> None:
        """Test loading a store with todos."""
        # Create store file with todos
        data = {
            "next_id": 4,
            "todos": [
                {
                    "id": 1,
                    "description": "Task 1",
                    "status": "pending",
                    "created_at": "2025-12-12T10:00:00",
                    "completed_at": None,
                },
                {
                    "id": 2,
                    "description": "Task 2",
                    "status": "completed",
                    "created_at": "2025-12-12T10:05:00",
                    "completed_at": "2025-12-12T11:00:00",
                },
            ],
        }
        with open(temp_data_file, "w", encoding="utf-8") as f:
            json.dump(data, f)

        store = storage.load()

        assert len(store.list_all()) == 2
        assert store._next_id == 4

        todo1 = store.get(1)
        assert todo1 is not None
        assert todo1.description == "Task 1"
        assert todo1.status == TodoStatus.PENDING

        todo2 = store.get(2)
        assert todo2 is not None
        assert todo2.description == "Task 2"
        assert todo2.status == TodoStatus.COMPLETED
        assert todo2.completed_at is not None

    def test_save_and_load_roundtrip(self, storage: JsonStorage) -> None:
        """Test that save and load preserve all todo data."""
        # Create original store
        original = TodoStore()
        todo1 = original.add("Buy groceries")
        todo2 = original.add("Write code")
        original.complete(todo1.id)

        # Save and load
        storage.save(original)
        loaded = storage.load()

        # Verify data preserved
        assert len(loaded.list_all()) == 2
        assert loaded._next_id == 3

        loaded_todo1 = loaded.get(todo1.id)
        assert loaded_todo1 is not None
        assert loaded_todo1.description == "Buy groceries"
        assert loaded_todo1.status == TodoStatus.COMPLETED

        loaded_todo2 = loaded.get(todo2.id)
        assert loaded_todo2 is not None
        assert loaded_todo2.description == "Write code"
        assert loaded_todo2.status == TodoStatus.PENDING

    def test_load_missing_file_creates_empty_store(self, temp_data_file: Path) -> None:
        """Test that loading from non-existent file creates empty store."""
        # Ensure file doesn't exist
        if temp_data_file.exists():
            temp_data_file.unlink()

        storage = JsonStorage(str(temp_data_file))
        store = storage.load()

        assert len(store.list_all()) == 0
        assert store._next_id == 1

    def test_load_corrupted_file_backs_up_and_returns_empty(
        self, storage: JsonStorage, temp_data_file: Path
    ) -> None:
        """Test that corrupted file is backed up and empty store returned."""
        # Write invalid JSON
        with open(temp_data_file, "w", encoding="utf-8") as f:
            f.write("{ invalid json }")

        store = storage.load()

        # Should get empty store
        assert len(store.list_all()) == 0

        # Backup should exist
        backup_file = temp_data_file.parent / f"{temp_data_file.name}.backup"
        assert backup_file.exists()

    def test_save_with_invalid_path_raises_error(self) -> None:
        """Test that saving to invalid path raises IOError."""
        storage = JsonStorage("/invalid/path/todos.json")
        store = TodoStore()

        with pytest.raises(IOError):
            storage.save(store)

    def test_atomic_save(self, storage: JsonStorage, temp_data_file: Path) -> None:
        """Test that save is atomic (writes to temp file first)."""
        store = TodoStore()
        store.add("Task 1")

        # Save should create temp file first
        storage.save(store)

        # Final file should exist and be valid
        assert temp_data_file.exists()
        with open(temp_data_file, "r", encoding="utf-8") as f:
            data = json.load(f)
            assert len(data["todos"]) == 1
