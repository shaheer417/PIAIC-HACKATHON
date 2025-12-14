"""
Tests for CLI commands.

Following TDD: These tests are written BEFORE implementation.
"""

import pytest
from click.testing import CliRunner
from pathlib import Path
from src.cli import cli


class TestCLI:
    """Test suite for CLI commands."""

    @pytest.fixture
    def runner(self) -> CliRunner:
        """Create a CLI test runner."""
        return CliRunner()

    @pytest.fixture
    def temp_data_dir(self, tmp_path: Path) -> Path:
        """Create a temporary data directory."""
        data_dir = tmp_path / "data"
        data_dir.mkdir()
        return data_dir

    def test_add_command_creates_todo(self, runner: CliRunner, temp_data_dir: Path) -> None:
        """Test that 'add' command creates a new todo."""
        result = runner.invoke(cli, ["--data-dir", str(temp_data_dir), "add", "Buy groceries"])

        assert result.exit_code == 0
        assert "Added todo" in result.output
        assert "Buy groceries" in result.output

    def test_add_command_with_empty_description_fails(
        self, runner: CliRunner, temp_data_dir: Path
    ) -> None:
        """Test that 'add' command with empty description shows error."""
        result = runner.invoke(cli, ["--data-dir", str(temp_data_dir), "add", ""])

        assert result.exit_code != 0
        assert "Description cannot be empty" in result.output

    def test_list_command_shows_all_todos(self, runner: CliRunner, temp_data_dir: Path) -> None:
        """Test that 'list' command shows all todos."""
        # Add some todos
        runner.invoke(cli, ["--data-dir", str(temp_data_dir), "add", "Task 1"])
        runner.invoke(cli, ["--data-dir", str(temp_data_dir), "add", "Task 2"])
        runner.invoke(cli, ["--data-dir", str(temp_data_dir), "add", "Task 3"])

        result = runner.invoke(cli, ["--data-dir", str(temp_data_dir), "list"])

        assert result.exit_code == 0
        assert "Task 1" in result.output
        assert "Task 2" in result.output
        assert "Task 3" in result.output

    def test_list_command_empty_store_shows_message(
        self, runner: CliRunner, temp_data_dir: Path
    ) -> None:
        """Test that 'list' command shows message when no todos."""
        result = runner.invoke(cli, ["--data-dir", str(temp_data_dir), "list"])

        assert result.exit_code == 0
        assert "No todos found" in result.output

    def test_list_command_with_status_pending_filter(
        self, runner: CliRunner, temp_data_dir: Path
    ) -> None:
        """Test filtering by pending status."""
        runner.invoke(cli, ["--data-dir", str(temp_data_dir), "add", "Task 1"])
        runner.invoke(cli, ["--data-dir", str(temp_data_dir), "add", "Task 2"])
        runner.invoke(cli, ["--data-dir", str(temp_data_dir), "add", "Task 3"])
        runner.invoke(cli, ["--data-dir", str(temp_data_dir), "complete", "2"])

        result = runner.invoke(
            cli, ["--data-dir", str(temp_data_dir), "list", "--status", "pending"]
        )

        assert result.exit_code == 0
        assert "Task 1" in result.output
        assert "Task 3" in result.output
        # Task 2 should not appear (it's completed)
        assert result.output.count("Task 2") == 0

    def test_list_command_with_status_completed_filter(
        self, runner: CliRunner, temp_data_dir: Path
    ) -> None:
        """Test filtering by completed status."""
        runner.invoke(cli, ["--data-dir", str(temp_data_dir), "add", "Task 1"])
        runner.invoke(cli, ["--data-dir", str(temp_data_dir), "add", "Task 2"])
        runner.invoke(cli, ["--data-dir", str(temp_data_dir), "complete", "1"])

        result = runner.invoke(
            cli, ["--data-dir", str(temp_data_dir), "list", "--status", "completed"]
        )

        assert result.exit_code == 0
        assert "Task 1" in result.output
        # Task 2 should not appear (it's pending)
        assert result.output.count("Task 2") == 0

    def test_complete_command_marks_todo_done(self, runner: CliRunner, temp_data_dir: Path) -> None:
        """Test that 'complete' command marks todo as done."""
        runner.invoke(cli, ["--data-dir", str(temp_data_dir), "add", "Buy milk"])

        result = runner.invoke(cli, ["--data-dir", str(temp_data_dir), "complete", "1"])

        assert result.exit_code == 0
        assert "completed" in result.output.lower()

        # Verify it shows as completed in list
        list_result = runner.invoke(cli, ["--data-dir", str(temp_data_dir), "list"])
        assert "X" in list_result.output or "completed" in list_result.output.lower()

    def test_complete_command_with_nonexistent_id_fails(
        self, runner: CliRunner, temp_data_dir: Path
    ) -> None:
        """Test that completing non-existent todo shows error."""
        result = runner.invoke(cli, ["--data-dir", str(temp_data_dir), "complete", "999"])

        assert result.exit_code != 0
        assert "not found" in result.output.lower()

    def test_update_command_changes_description(
        self, runner: CliRunner, temp_data_dir: Path
    ) -> None:
        """Test that 'update' command changes todo description."""
        runner.invoke(cli, ["--data-dir", str(temp_data_dir), "add", "Buy milk"])

        result = runner.invoke(
            cli, ["--data-dir", str(temp_data_dir), "update", "1", "Buy organic milk"]
        )

        assert result.exit_code == 0
        assert "updated" in result.output.lower()

        # Verify change in list
        list_result = runner.invoke(cli, ["--data-dir", str(temp_data_dir), "list"])
        assert "Buy organic milk" in list_result.output

    def test_update_command_with_nonexistent_id_fails(
        self, runner: CliRunner, temp_data_dir: Path
    ) -> None:
        """Test that updating non-existent todo shows error."""
        result = runner.invoke(
            cli, ["--data-dir", str(temp_data_dir), "update", "999", "New description"]
        )

        assert result.exit_code != 0
        assert "not found" in result.output.lower()

    def test_delete_command_removes_todo(self, runner: CliRunner, temp_data_dir: Path) -> None:
        """Test that 'delete' command removes a todo."""
        runner.invoke(cli, ["--data-dir", str(temp_data_dir), "add", "Buy milk"])

        result = runner.invoke(cli, ["--data-dir", str(temp_data_dir), "delete", "1"])

        assert result.exit_code == 0
        assert "deleted" in result.output.lower()

        # Verify it's gone from list
        list_result = runner.invoke(cli, ["--data-dir", str(temp_data_dir), "list"])
        assert "No todos found" in list_result.output

    def test_delete_command_with_nonexistent_id_fails(
        self, runner: CliRunner, temp_data_dir: Path
    ) -> None:
        """Test that deleting non-existent todo shows error."""
        result = runner.invoke(cli, ["--data-dir", str(temp_data_dir), "delete", "999"])

        assert result.exit_code != 0
        assert "not found" in result.output.lower()

    def test_help_command_shows_usage(self, runner: CliRunner) -> None:
        """Test that '--help' shows usage information."""
        result = runner.invoke(cli, ["--help"])

        assert result.exit_code == 0
        assert "Usage:" in result.output
        assert "add" in result.output
        assert "list" in result.output
        assert "complete" in result.output
        assert "update" in result.output
        assert "delete" in result.output

    def test_data_persists_across_commands(self, runner: CliRunner, temp_data_dir: Path) -> None:
        """Test that data persists across multiple CLI invocations."""
        # Add a todo
        runner.invoke(cli, ["--data-dir", str(temp_data_dir), "add", "Persistent task"])

        # List in a separate invocation
        result = runner.invoke(cli, ["--data-dir", str(temp_data_dir), "list"])

        assert "Persistent task" in result.output
