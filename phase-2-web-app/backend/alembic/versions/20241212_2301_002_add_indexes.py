"""Add database indexes for performance

Revision ID: 002_add_indexes
Revises: 001_initial_schema
Create Date: 2024-12-12 23:01:00.000000

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '002_add_indexes'
down_revision = '001_initial_schema'
branch_labels = None
depends_on = None


def upgrade() -> None:
    """Create indexes for frequently queried columns"""

    # Index on users.email for faster login lookups
    # Note: email already has a unique constraint which creates an index,
    # but we'll make it explicit here for documentation
    # op.create_index('ix_users_email', 'users', ['email'], unique=True)

    # Index on todos.user_id for faster user-specific queries
    op.create_index('ix_todos_user_id', 'todos', ['user_id'], unique=False)

    # Index on todos.status for faster filtering
    op.create_index('ix_todos_status', 'todos', ['status'], unique=False)

    # Index on todos.created_at for faster sorting
    op.create_index('ix_todos_created_at', 'todos', ['created_at'], unique=False)

    # Composite index on user_id + status for common query pattern
    op.create_index('ix_todos_user_id_status', 'todos', ['user_id', 'status'], unique=False)

    # Composite index on user_id + created_at for sorted user queries
    op.create_index('ix_todos_user_id_created_at', 'todos', ['user_id', 'created_at'], unique=False)


def downgrade() -> None:
    """Drop all indexes"""

    op.drop_index('ix_todos_user_id_created_at', table_name='todos')
    op.drop_index('ix_todos_user_id_status', table_name='todos')
    op.drop_index('ix_todos_created_at', table_name='todos')
    op.drop_index('ix_todos_status', table_name='todos')
    op.drop_index('ix_todos_user_id', table_name='todos')
    # op.drop_index('ix_users_email', table_name='users')
