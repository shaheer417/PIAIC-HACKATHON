/**
 * Authentication Store
 * Zustand store for managing authentication state
 */
import { create } from 'zustand';
import api, { getErrorMessage } from '../lib/api';
import { setToken, setUser, clearAuth, getToken, getUser, isAuthenticated } from '../lib/auth';
import type {
  User,
  LoginRequest,
  RegisterRequest,
  TokenResponse,
} from '../lib/types';

interface AuthState {
  user: User | null;
  token: string | null;
  isAuthenticated: boolean;
  loading: boolean;
  error: string | null;

  // Actions
  login: (credentials: LoginRequest) => Promise<void>;
  register: (data: RegisterRequest) => Promise<void>;
  logout: () => void;
  checkAuth: () => void;
  clearError: () => void;
}

export const useAuthStore = create<AuthState>((set, get) => ({
  // Initial state
  user: null,
  token: null,
  isAuthenticated: false,
  loading: false,
  error: null,

  /**
   * Login user with email and password
   */
  login: async (credentials: LoginRequest) => {
    set({ loading: true, error: null });

    try {
      const response = await api.post<TokenResponse>('/api/auth/login', credentials);
      const { access_token, user } = response.data;

      // Store token and user
      setToken(access_token);
      setUser(user);

      set({
        user,
        token: access_token,
        isAuthenticated: true,
        loading: false,
        error: null,
      });
    } catch (error) {
      const errorMessage = getErrorMessage(error);
      set({
        user: null,
        token: null,
        isAuthenticated: false,
        loading: false,
        error: errorMessage,
      });
      throw error;
    }
  },

  /**
   * Register new user
   */
  register: async (data: RegisterRequest) => {
    set({ loading: true, error: null });

    try {
      await api.post('/api/auth/register', data);

      set({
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
   * Logout user
   */
  logout: () => {
    // Optional: Call logout endpoint
    // api.post('/api/auth/logout').catch(() => {
    //   // Ignore errors on logout
    // });

    // Clear local storage
    clearAuth();

    set({
      user: null,
      token: null,
      isAuthenticated: false,
      loading: false,
      error: null,
    });
  },

  /**
   * Check authentication status on app load
   */
  checkAuth: () => {
    const token = getToken();
    const user = getUser();

    if (token && user && isAuthenticated()) {
      set({
        user: user as User,
        token,
        isAuthenticated: true,
      });
    } else {
      clearAuth();
      set({
        user: null,
        token: null,
        isAuthenticated: false,
      });
    }
  },

  /**
   * Clear error message
   */
  clearError: () => {
    set({ error: null });
  },
}));

// Export a hook for convenience
export const useAuth = () => {
  const { user, isAuthenticated, loading, error, login, logout, checkAuth } = useAuthStore();
  return { user, isAuthenticated, loading, error, login, logout, checkAuth };
};
