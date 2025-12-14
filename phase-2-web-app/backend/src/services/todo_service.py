"""
Todo Service
Business logic for todo CRUD operations
"""
from datetime import datetime
from typing import Optional, List
from sqlalchemy.ext.asyncio import AsyncSession
from sqlmodel import select
from fastapi import HTTPException, status

from ..models.todo import Todo, TodoStatus
from ..schemas.todo import TodoCreate, TodoUpdate


async def create_todo(
    session: AsyncSession,
    todo_data: TodoCreate,
    user_id: int
) -> Todo:
    """
    Create a new todo for a user

    Args:
        session: Database session
        todo_data: Todo creation data
        user_id: Owner user ID

    Returns:
        Created todo object
    """
    todo = Todo(
        description=todo_data.description,
        status=TodoStatus.PENDING,
        user_id=user_id
    )

    session.add(todo)
    await session.commit()
    await session.refresh(todo)

    return todo


async def get_todo_by_id(
    session: AsyncSession,
    todo_id: int,
    user_id: int
) -> Optional[Todo]:
    """
    Get a todo by ID (with user ownership check)

    Args:
        session: Database session
        todo_id: Todo ID
        user_id: Owner user ID

    Returns:
        Todo object if found and owned by user, None otherwise
    """
    result = await session.execute(
        select(Todo).where(
            Todo.id == todo_id,
            Todo.user_id == user_id
        )
    )
    return result.scalar_one_or_none()


async def list_todos(
    session: AsyncSession,
    user_id: int,
    status: Optional[TodoStatus] = None,
    skip: int = 0,
    limit: int = 100
) -> tuple[List[Todo], int]:
    """
    List todos for a user with optional filtering

    Args:
        session: Database session
        user_id: Owner user ID
        status: Optional status filter (pending or completed)
        skip: Number of todos to skip (for pagination)
        limit: Maximum number of todos to return

    Returns:
        Tuple of (list of todos, total count)
    """
    # Build query
    query = select(Todo).where(Todo.user_id == user_id)

    # Apply status filter if provided
    if status is not None:
        query = query.where(Todo.status == status)

    # Get total count
    count_query = select(Todo).where(Todo.user_id == user_id)
    if status is not None:
        count_query = count_query.where(Todo.status == status)
    count_result = await session.execute(count_query)
    total = len(count_result.all())

    # Apply ordering (newest first)
    query = query.order_by(Todo.created_at.desc())

    # Apply pagination
    query = query.offset(skip).limit(limit)

    # Execute query
    result = await session.execute(query)
    todos = result.scalars().all()

    return list(todos), total


async def update_todo(
    session: AsyncSession,
    todo_id: int,
    user_id: int,
    todo_data: TodoUpdate
) -> Optional[Todo]:
    """
    Update a todo's description

    Args:
        session: Database session
        todo_id: Todo ID
        user_id: Owner user ID
        todo_data: Update data

    Returns:
        Updated todo object if found, None otherwise

    Raises:
        HTTPException 403: If todo doesn't belong to user
    """
    # Get todo
    todo = await get_todo_by_id(session, todo_id, user_id)
    if not todo:
        return None

    # Update description
    todo.description = todo_data.description

    session.add(todo)
    await session.commit()
    await session.refresh(todo)

    return todo


async def complete_todo(
    session: AsyncSession,
    todo_id: int,
    user_id: int
) -> Optional[Todo]:
    """
    Mark a todo as completed

    Args:
        session: Database session
        todo_id: Todo ID
        user_id: Owner user ID

    Returns:
        Updated todo object if found, None otherwise
    """
    # Get todo
    todo = await get_todo_by_id(session, todo_id, user_id)
    if not todo:
        return None

    # Mark as completed
    todo.status = TodoStatus.COMPLETED
    todo.completed_at = datetime.utcnow()

    session.add(todo)
    await session.commit()
    await session.refresh(todo)

    return todo


async def uncomplete_todo(
    session: AsyncSession,
    todo_id: int,
    user_id: int
) -> Optional[Todo]:
    """
    Mark a todo as pending (uncomplete it)

    Args:
        session: Database session
        todo_id: Todo ID
        user_id: Owner user ID

    Returns:
        Updated todo object if found, None otherwise
    """
    # Get todo
    todo = await get_todo_by_id(session, todo_id, user_id)
    if not todo:
        return None

    # Mark as pending
    todo.status = TodoStatus.PENDING
    todo.completed_at = None

    session.add(todo)
    await session.commit()
    await session.refresh(todo)

    return todo


async def delete_todo(
    session: AsyncSession,
    todo_id: int,
    user_id: int
) -> bool:
    """
    Delete a todo

    Args:
        session: Database session
        todo_id: Todo ID
        user_id: Owner user ID

    Returns:
        True if deleted, False if not found
    """
    # Get todo
    todo = await get_todo_by_id(session, todo_id, user_id)
    if not todo:
        return False

    # Delete todo
    await session.delete(todo)
    await session.commit()

    return True
