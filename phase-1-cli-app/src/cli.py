"""
Command-line interface for the Todo application.

This module provides all CLI commands for managing todos.
"""

from pathlib import Path
from typing import Optional

import click
from src.models import TodoStatus
from src.storage import JsonStorage


# Default data directory
DEFAULT_DATA_DIR = Path.home() / ".todo-cli" / "data"
DEFAULT_DATA_FILE = "todos.json"


@click.group()
@click.option(
    "--data-dir",
    type=click.Path(path_type=Path),  # type: ignore[type-var]
    default=DEFAULT_DATA_DIR,
    help="Directory for storing todo data",
)
@click.pass_context
def cli(ctx: click.Context, data_dir: Path) -> None:
    """
    Todo CLI - A simple command-line todo application.

    Manage your todos with easy commands: add, list, complete, update, and delete.
    """
    # Ensure context object exists
    ctx.ensure_object(dict)

    # Set up storage
    data_dir.mkdir(parents=True, exist_ok=True)
    data_file = data_dir / DEFAULT_DATA_FILE
    ctx.obj["storage"] = JsonStorage(str(data_file))


@cli.command()
@click.argument("description", required=True)
@click.pass_context
def add(ctx: click.Context, description: str) -> None:
    """
    Add a new todo.

    DESCRIPTION: What needs to be done (required)

    Examples:
        todo add "Buy groceries"
        todo add "Write documentation"
    """
    try:
        storage: JsonStorage = ctx.obj["storage"]
        store = storage.load()

        # Validate description
        if not description or description.strip() == "":
            raise click.ClickException("Description cannot be empty")

        # Add todo
        todo = store.add(description)

        # Save
        storage.save(store)

        click.echo(click.style(f"[OK] Added todo #{todo.id}: {todo.description}", fg="green"))

    except ValueError as e:
        raise click.ClickException(str(e))
    except Exception as e:
        raise click.ClickException(f"Failed to add todo: {e}")


@cli.command()
@click.option(
    "--status",
    type=click.Choice(["pending", "completed"], case_sensitive=False),
    help="Filter by status",
)
@click.pass_context
def list(ctx: click.Context, status: Optional[str]) -> None:  # pylint: disable=redefined-builtin
    """
    List all todos.

    Use --status to filter by pending or completed.

    Examples:
        todo list
        todo list --status pending
        todo list --status completed
    """
    try:
        storage: JsonStorage = ctx.obj["storage"]
        store = storage.load()

        # Get todos based on filter
        if status:
            todo_status = TodoStatus(status)
            todos = store.filter_by_status(todo_status)
            status_label = status.title()
        else:
            todos = store.list_all()
            status_label = "All"

        # Display todos
        if not todos:
            click.echo(
                click.style("No todos found. Add one with 'todo add <description>'", fg="yellow")
            )
            return

        click.echo(click.style(f"\n{status_label} Todos:", fg="cyan", bold=True))
        click.echo("-" * 80)

        for todo in todos:
            # Format output
            check = "X" if todo.status == TodoStatus.COMPLETED else " "
            color = "green" if todo.status == TodoStatus.COMPLETED else "white"

            # Truncate long descriptions
            desc = todo.description
            if len(desc) > 60:
                desc = desc[:57] + "..."

            date_str = todo.created_at.strftime("%Y-%m-%d %H:%M")

            click.echo(
                f"[{click.style(check, fg=color)}] "
                f"{click.style(str(todo.id), fg='cyan')}. "
                f"{click.style(desc, fg=color)} "
                f"{click.style(f'({date_str})', fg='white', dim=True)}"
            )

        click.echo("-" * 80)
        click.echo(f"Total: {len(todos)} todo(s)\n")

    except Exception as e:
        raise click.ClickException(f"Failed to list todos: {e}")


@cli.command()
@click.argument("todo_id", type=int)
@click.pass_context
def complete(ctx: click.Context, todo_id: int) -> None:
    """
    Mark a todo as completed.

    TODO_ID: The ID of the todo to complete

    Examples:
        todo complete 1
        todo complete 5
    """
    try:
        storage: JsonStorage = ctx.obj["storage"]
        store = storage.load()

        # Complete todo
        success = store.complete(todo_id)

        if not success:
            raise click.ClickException(f"Todo #{todo_id} not found")

        # Save
        storage.save(store)

        todo = store.get(todo_id)
        assert todo is not None  # We just completed it, so it must exist
        click.echo(click.style(f"[OK] Completed todo #{todo_id}: {todo.description}", fg="green"))

    except click.ClickException:
        raise
    except Exception as e:
        raise click.ClickException(f"Failed to complete todo: {e}")


@cli.command()
@click.argument("todo_id", type=int)
@click.argument("new_description", required=True)
@click.pass_context
def update(ctx: click.Context, todo_id: int, new_description: str) -> None:
    """
    Update a todo's description.

    TODO_ID: The ID of the todo to update
    NEW_DESCRIPTION: The new description text

    Examples:
        todo update 1 "Buy organic groceries"
        todo update 3 "Finish project by Friday"
    """
    try:
        storage: JsonStorage = ctx.obj["storage"]
        store = storage.load()

        # Validate description
        if not new_description or new_description.strip() == "":
            raise click.ClickException("Description cannot be empty")

        # Update todo
        success = store.update(todo_id, new_description)

        if not success:
            raise click.ClickException(f"Todo #{todo_id} not found")

        # Save
        storage.save(store)

        click.echo(click.style(f"[OK] Updated todo #{todo_id}: {new_description}", fg="green"))

    except click.ClickException:
        raise
    except ValueError as e:
        raise click.ClickException(str(e))
    except Exception as e:
        raise click.ClickException(f"Failed to update todo: {e}")


@cli.command()
@click.argument("todo_id", type=int)
@click.pass_context
def delete(ctx: click.Context, todo_id: int) -> None:
    """
    Delete a todo permanently.

    TODO_ID: The ID of the todo to delete

    Examples:
        todo delete 1
        todo delete 5
    """
    try:
        storage: JsonStorage = ctx.obj["storage"]
        store = storage.load()

        # Get todo for display before deleting
        todo = store.get(todo_id)
        if not todo:
            raise click.ClickException(f"Todo #{todo_id} not found")

        # Delete todo
        success = store.delete(todo_id)

        if not success:
            raise click.ClickException(f"Todo #{todo_id} not found")

        # Save
        storage.save(store)

        click.echo(click.style(f"[OK] Deleted todo #{todo_id}: {todo.description}", fg="red"))

    except click.ClickException:
        raise
    except Exception as e:
        raise click.ClickException(f"Failed to delete todo: {e}")


if __name__ == "__main__":
    cli()  # pylint: disable=no-value-for-parameter
