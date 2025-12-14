/**
 * Todo Store
 * Zustand store for managing todos state
 */
import { create } from 'zustand';
import api, { getErrorMessage } from '../lib/api';
import type { Todo, TodoCreate, TodoUpdate, TodoFilter } from '../lib/types';

interface TodoState {
  todos: Todo[];
  loading: boolean;
  error: string | null;
  filter: TodoFilter;

  // Actions
  fetchTodos: () => Promise<void>;
  addTodo: (data: TodoCreate) => Promise<void>;
  toggleTodo: (id: number) => Promise<void>;
  updateTodo: (id: number, data: TodoUpdate) => Promise<void>;
  deleteTodo: (id: number) => Promise<void>;
  setFilter: (filter: TodoFilter) => void;
  getFilteredTodos: () => Todo[];
  clearError: () => void;
}

export const useTodoStore = create<TodoState>((set, get) => ({
  // Initial state
  todos: [],
  loading: false,
  error: null,
  filter: 'all',

  /**
   * Fetch all todos from API
   */
  fetchTodos: async () => {
    set({ loading: true, error: null });

    try {
      const response = await api.get<{ todos: Todo[]; total: number }>('/api/todos');
      set({
        todos: response.data.todos,
        loading: false,
        error: null,
      });
    } catch (error) {
      const errorMessage = getErrorMessage(error);
      set({
        loading: false,
        error: errorMessage,
      });
      throw error;
    }
  },

  /**
   * Add new todo
   */
  addTodo: async (data: TodoCreate) => {
    set({ loading: true, error: null });

    try {
      const response = await api.post<Todo>('/api/todos', data);
      const newTodo = response.data;

      set((state) => ({
        todos: [newTodo, ...state.todos], // Add to beginning
        loading: false,
        error: null,
      }));
    } catch (error) {
      const errorMessage = getErrorMessage(error);
      set({
        loading: false,
        error: errorMessage,
      });
      throw error;
    }
  },

  /**
   * Toggle todo completion status
   */
  toggleTodo: async (id: number) => {
    set({ error: null });

    // Optimistic update
    const originalTodos = get().todos;
    const todo = originalTodos.find((t) => t.id === id);
    if (!todo) return;

    const updatedStatus = todo.status === 'completed' ? 'pending' : 'completed';
    set((state) => ({
      todos: state.todos.map((t) =>
        t.id === id
          ? {
              ...t,
              status: updatedStatus,
              completed_at: updatedStatus === 'completed' ? new Date().toISOString() : null,
            }
          : t
      ),
    }));

    try {
      // API call to toggle completion
      const endpoint = todo.status === 'completed'
        ? `/api/todos/${id}/uncomplete`
        : `/api/todos/${id}/complete`;
      const response = await api.patch<Todo>(endpoint);
      const updatedTodo = response.data;

      set((state) => ({
        todos: state.todos.map((t) => (t.id === id ? updatedTodo : t)),
      }));
    } catch (error) {
      // Revert on error
      set({ todos: originalTodos });
      const errorMessage = getErrorMessage(error);
      set({ error: errorMessage });
      throw error;
    }
  },

  /**
   * Update todo description
   */
  updateTodo: async (id: number, data: TodoUpdate) => {
    set({ error: null });

    // Optimistic update
    const originalTodos = get().todos;
    set((state) => ({
      todos: state.todos.map((t) => (t.id === id ? { ...t, description: data.description } : t)),
    }));

    try {
      const response = await api.put<Todo>(`/api/todos/${id}`, data);
      const updatedTodo = response.data;

      set((state) => ({
        todos: state.todos.map((t) => (t.id === id ? updatedTodo : t)),
      }));
    } catch (error) {
      // Revert on error
      set({ todos: originalTodos });
      const errorMessage = getErrorMessage(error);
      set({ error: errorMessage });
      throw error;
    }
  },

  /**
   * Delete todo
   */
  deleteTodo: async (id: number) => {
    set({ error: null });

    // Optimistic update
    const originalTodos = get().todos;
    set((state) => ({
      todos: state.todos.filter((t) => t.id !== id),
    }));

    try {
      await api.delete(`/api/todos/${id}`);
    } catch (error) {
      // Revert on error
      set({ todos: originalTodos });
      const errorMessage = getErrorMessage(error);
      set({ error: errorMessage });
      throw error;
    }
  },

  /**
   * Set current filter
   */
  setFilter: (filter: TodoFilter) => {
    set({ filter });
  },

  /**
   * Get filtered todos based on current filter
   */
  getFilteredTodos: () => {
    const { todos, filter } = get();

    if (filter === 'all') {
      return todos;
    }

    return todos.filter((todo) => todo.status === filter);
  },

  /**
   * Clear error message
   */
  clearError: () => {
    set({ error: null });
  },
}));

// Export convenience hooks
export const useTodos = () => {
  const { todos, loading, error, fetchTodos, getFilteredTodos } = useTodoStore();
  return { todos, loading, error, fetchTodos, getFilteredTodos };
};

export const useTodoActions = () => {
  const { addTodo, toggleTodo, updateTodo, deleteTodo, setFilter, clearError } = useTodoStore();
  return { addTodo, toggleTodo, updateTodo, deleteTodo, setFilter, clearError };
};
