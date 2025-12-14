/**
 * Todos Page
 * Main todo management interface
 */
'use client';

import React, { useEffect } from 'react';
import ProtectedRoute from '@/components/auth/ProtectedRoute';
import Navbar from '@/components/ui/Navbar';
import AddTodoForm from '@/components/todos/AddTodoForm';
import TodoList from '@/components/todos/TodoList';
import TodoFilters from '@/components/todos/TodoFilters';
import { useTodoStore } from '@/store/todoStore';
import type { TodoFilter } from '@/lib/types';

function TodosPageContent() {
  const {
    fetchTodos,
    addTodo,
    toggleTodo,
    updateTodo,
    deleteTodo,
    getFilteredTodos,
    setFilter,
    loading,
    error,
    filter,
    todos,
  } = useTodoStore();

  const filteredTodos = getFilteredTodos();

  // Fetch todos on mount
  useEffect(() => {
    fetchTodos();
  }, [fetchTodos]);

  // Handle add todo
  const handleAddTodo = async (description: string) => {
    await addTodo({ description });
  };

  // Handle toggle todo
  const handleToggleTodo = async (id: number) => {
    await toggleTodo(id);
  };

  // Handle edit todo
  const handleEditTodo = async (id: number, description: string) => {
    await updateTodo(id, { description });
  };

  // Handle delete todo
  const handleDeleteTodo = async (id: number) => {
    await deleteTodo(id);
  };

  // Handle filter change
  const handleFilterChange = (newFilter: TodoFilter) => {
    setFilter(newFilter);
  };

  // Calculate counts for filters
  const counts = {
    all: todos.length,
    pending: todos.filter((t) => t.status === 'pending').length,
    completed: todos.filter((t) => t.status === 'completed').length,
  };

  return (
    <div className="min-h-screen bg-gray-50">
      <Navbar />

      <main className="max-w-4xl mx-auto px-4 py-8">
        <div className="mb-8">
          <h1 className="text-3xl font-bold text-gray-900 mb-2">My Todos</h1>
          <p className="text-gray-600">
            Manage your tasks and stay organized
          </p>
        </div>

        {/* Add Todo Form */}
        <div className="mb-6">
          <AddTodoForm onAdd={handleAddTodo} loading={loading} />
        </div>

        {/* Filter Tabs */}
        <div className="mb-6 bg-white rounded-lg shadow-sm">
          <TodoFilters
            currentFilter={filter}
            onFilterChange={handleFilterChange}
            counts={counts}
          />
        </div>

        {/* Todo List */}
        <div className="bg-white rounded-lg shadow-sm p-6">
          <TodoList
            todos={filteredTodos}
            loading={loading}
            error={error}
            onToggle={handleToggleTodo}
            onEdit={handleEditTodo}
            onDelete={handleDeleteTodo}
          />
        </div>

        {/* Stats */}
        {todos.length > 0 && (
          <div className="mt-6 text-center text-sm text-gray-600">
            {counts.completed} of {counts.all} todos completed
          </div>
        )}
      </main>
    </div>
  );
}

export default function TodosPage() {
  return (
    <ProtectedRoute>
      <TodosPageContent />
    </ProtectedRoute>
  );
}
