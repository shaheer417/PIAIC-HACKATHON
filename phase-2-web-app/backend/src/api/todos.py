"""
Todo API Endpoints
FastAPI router for todo CRUD operations
"""
from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession

from ..core.database import get_session
from ..middleware.auth_middleware import get_current_user_id
from ..models.todo import TodoStatus
from ..schemas.todo import TodoCreate, TodoUpdate, TodoResponse, TodoListResponse
from ..services import todo_service


router = APIRouter()


@router.post(
    "/",
    response_model=TodoResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create new todo",
    description="Create a new todo for the authenticated user",
)
async def create_todo(
    todo_data: TodoCreate,
    user_id: int = Depends(get_current_user_id),
    session: AsyncSession = Depends(get_session)
) -> TodoResponse:
    """
    Create a new todo

    - **description**: Todo task description (1-500 characters)

    Returns created todo with auto-generated ID
    """
    todo = await todo_service.create_todo(session, todo_data, user_id)
    return TodoResponse.from_orm(todo)


@router.get(
    "/",
    response_model=TodoListResponse,
    status_code=status.HTTP_200_OK,
    summary="List todos",
    description="Get all todos for the authenticated user with optional filtering",
)
async def list_todos(
    status_filter: Optional[TodoStatus] = Query(None, alias="status", description="Filter by status (pending or completed)"),
    skip: int = Query(0, ge=0, description="Number of todos to skip"),
    limit: int = Query(100, ge=1, le=100, description="Maximum number of todos to return"),
    user_id: int = Depends(get_current_user_id),
    session: AsyncSession = Depends(get_session)
) -> TodoListResponse:
    """
    List todos for authenticated user

    Query parameters:
    - **status**: Filter by status (pending or completed) - optional
    - **skip**: Number of todos to skip (for pagination) - default 0
    - **limit**: Maximum number of todos to return - default 100, max 100

    Returns list of todos with pagination info
    """
    todos, total = await todo_service.list_todos(
        session,
        user_id,
        status=status_filter,
        skip=skip,
        limit=limit
    )

    return TodoListResponse(
        todos=[TodoResponse.from_orm(todo) for todo in todos],
        total=total,
        skip=skip,
        limit=limit
    )


@router.get(
    "/{todo_id}",
    response_model=TodoResponse,
    status_code=status.HTTP_200_OK,
    summary="Get todo by ID",
    description="Get a specific todo by ID",
)
async def get_todo(
    todo_id: int,
    user_id: int = Depends(get_current_user_id),
    session: AsyncSession = Depends(get_session)
) -> TodoResponse:
    """
    Get a todo by ID

    - **todo_id**: Todo ID to retrieve

    Returns todo if found and owned by authenticated user

    Raises:
    - 404: Todo not found or not owned by user
    """
    todo = await todo_service.get_todo_by_id(session, todo_id, user_id)

    if not todo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found"
        )

    return TodoResponse.from_orm(todo)


@router.put(
    "/{todo_id}",
    response_model=TodoResponse,
    status_code=status.HTTP_200_OK,
    summary="Update todo",
    description="Update a todo's description",
)
async def update_todo(
    todo_id: int,
    todo_data: TodoUpdate,
    user_id: int = Depends(get_current_user_id),
    session: AsyncSession = Depends(get_session)
) -> TodoResponse:
    """
    Update a todo's description

    - **todo_id**: Todo ID to update
    - **description**: New description

    Returns updated todo

    Raises:
    - 404: Todo not found or not owned by user
    """
    todo = await todo_service.update_todo(session, todo_id, user_id, todo_data)

    if not todo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found"
        )

    return TodoResponse.from_orm(todo)


@router.patch(
    "/{todo_id}/complete",
    response_model=TodoResponse,
    status_code=status.HTTP_200_OK,
    summary="Mark todo as complete",
    description="Mark a todo as completed",
)
async def complete_todo(
    todo_id: int,
    user_id: int = Depends(get_current_user_id),
    session: AsyncSession = Depends(get_session)
) -> TodoResponse:
    """
    Mark a todo as completed

    - **todo_id**: Todo ID to complete

    Returns updated todo with completed status and timestamp

    Raises:
    - 404: Todo not found or not owned by user
    """
    todo = await todo_service.complete_todo(session, todo_id, user_id)

    if not todo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found"
        )

    return TodoResponse.from_orm(todo)


@router.patch(
    "/{todo_id}/uncomplete",
    response_model=TodoResponse,
    status_code=status.HTTP_200_OK,
    summary="Mark todo as pending",
    description="Mark a completed todo as pending (uncomplete it)",
)
async def uncomplete_todo(
    todo_id: int,
    user_id: int = Depends(get_current_user_id),
    session: AsyncSession = Depends(get_session)
) -> TodoResponse:
    """
    Mark a todo as pending (uncomplete it)

    - **todo_id**: Todo ID to uncomplete

    Returns updated todo with pending status

    Raises:
    - 404: Todo not found or not owned by user
    """
    todo = await todo_service.uncomplete_todo(session, todo_id, user_id)

    if not todo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found"
        )

    return TodoResponse.from_orm(todo)


@router.delete(
    "/{todo_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete todo",
    description="Delete a todo",
)
async def delete_todo(
    todo_id: int,
    user_id: int = Depends(get_current_user_id),
    session: AsyncSession = Depends(get_session)
) -> None:
    """
    Delete a todo

    - **todo_id**: Todo ID to delete

    Returns 204 No Content on success

    Raises:
    - 404: Todo not found or not owned by user
    """
    deleted = await todo_service.delete_todo(session, todo_id, user_id)

    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found"
        )
