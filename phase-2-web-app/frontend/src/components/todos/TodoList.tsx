/**
 * TodoList Component
 * Displays a list of todos with loading and error states
 */
'use client';

import React from 'react';
import TodoItem from './TodoItem';
import EmptyState from './EmptyState';
import LoadingSpinner from '@/components/ui/LoadingSpinner';
import type { Todo } from '@/lib/types';

interface TodoListProps {
  todos: Todo[];
  loading: boolean;
  error: string | null;
  onToggle: (id: number) => Promise<void>;
  onEdit: (id: number, description: string) => Promise<void>;
  onDelete: (id: number) => Promise<void>;
}

const TodoList: React.FC<TodoListProps> = ({
  todos,
  loading,
  error,
  onToggle,
  onEdit,
  onDelete,
}) => {
  // Loading state
  if (loading && todos.length === 0) {
    return (
      <div className="flex justify-center items-center py-12">
        <LoadingSpinner size="lg" />
      </div>
    );
  }

  // Error state
  if (error) {
    return (
      <div className="text-center py-12">
        <svg
          className="mx-auto h-12 w-12 text-red-400"
          fill="none"
          viewBox="0 0 24 24"
          stroke="currentColor"
        >
          <path
            strokeLinecap="round"
            strokeLinejoin="round"
            strokeWidth={2}
            d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z"
          />
        </svg>
        <h3 className="mt-4 text-lg font-medium text-gray-900">Error loading todos</h3>
        <p className="mt-2 text-sm text-red-600">{error}</p>
      </div>
    );
  }

  // Empty state
  if (todos.length === 0) {
    return <EmptyState />;
  }

  // Todo list
  return (
    <div className="space-y-3">
      {todos.map((todo) => (
        <TodoItem
          key={todo.id}
          todo={todo}
          onToggle={onToggle}
          onEdit={onEdit}
          onDelete={onDelete}
        />
      ))}
    </div>
  );
};

export default TodoList;
