/**
 * SignupForm Component Tests
 * TDD - Written before implementation
 */
import { describe, it, expect, vi, beforeEach } from 'vitest';
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import '@testing-library/jest-dom';
import SignupForm from '@/components/auth/SignupForm';

describe('SignupForm Component', () => {
  beforeEach(() => {
    vi.clearAllMocks();
  });

  it('renders signup form with all fields', () => {
    render(<SignupForm />);

    expect(screen.getByLabelText(/name/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/email/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/^password/i)).toBeInTheDocument();
    expect(screen.getByRole('button', { name: /sign up/i })).toBeInTheDocument();
  });

  it('displays required field indicators', () => {
    render(<SignupForm />);

    const nameLabel = screen.getByText(/name/i);
    const emailLabel = screen.getByText(/email/i);
    const passwordLabel = screen.getByText(/^password/i);

    // Should show asterisks for required fields
    expect(nameLabel.parentElement?.textContent).toContain('*');
    expect(emailLabel.parentElement?.textContent).toContain('*');
    expect(passwordLabel.parentElement?.textContent).toContain('*');
  });

  it('validates empty name field', async () => {
    render(<SignupForm />);

    const submitButton = screen.getByRole('button', { name: /sign up/i });
    fireEvent.click(submitButton);

    await waitFor(() => {
      expect(screen.getByText(/name is required/i)).toBeInTheDocument();
    });
  });

  it('validates empty email field', async () => {
    render(<SignupForm />);

    const submitButton = screen.getByRole('button', { name: /sign up/i });
    fireEvent.click(submitButton);

    await waitFor(() => {
      expect(screen.getByText(/email is required/i)).toBeInTheDocument();
    });
  });

  it('validates empty password field', async () => {
    render(<SignupForm />);

    const submitButton = screen.getByRole('button', { name: /sign up/i });
    fireEvent.click(submitButton);

    await waitFor(() => {
      expect(screen.getByText(/password is required/i)).toBeInTheDocument();
    });
  });

  it('validates email format', async () => {
    render(<SignupForm />);

    const emailInput = screen.getByLabelText(/email/i);
    fireEvent.change(emailInput, { target: { value: 'invalid-email' } });
    fireEvent.blur(emailInput);

    await waitFor(() => {
      expect(screen.getByText(/invalid email/i)).toBeInTheDocument();
    });
  });

  it('validates password length (minimum 8 characters)', async () => {
    render(<SignupForm />);

    const passwordInput = screen.getByLabelText(/^password/i);
    fireEvent.change(passwordInput, { target: { value: 'short' } });
    fireEvent.blur(passwordInput);

    await waitFor(() => {
      expect(screen.getByText(/at least 8 characters/i)).toBeInTheDocument();
    });
  });

  it('validates password contains letter', async () => {
    render(<SignupForm />);

    const passwordInput = screen.getByLabelText(/^password/i);
    fireEvent.change(passwordInput, { target: { value: '12345678' } });
    fireEvent.blur(passwordInput);

    await waitFor(() => {
      expect(screen.getByText(/contain at least one letter/i)).toBeInTheDocument();
    });
  });

  it('validates password contains number', async () => {
    render(<SignupForm />);

    const passwordInput = screen.getByLabelText(/^password/i);
    fireEvent.change(passwordInput, { target: { value: 'OnlyLetters' } });
    fireEvent.blur(passwordInput);

    await waitFor(() => {
      expect(screen.getByText(/contain at least one number/i)).toBeInTheDocument();
    });
  });

  it('validates name length (max 100 characters)', async () => {
    render(<SignupForm />);

    const nameInput = screen.getByLabelText(/name/i);
    fireEvent.change(nameInput, { target: { value: 'A'.repeat(101) } });
    fireEvent.blur(nameInput);

    await waitFor(() => {
      expect(screen.getByText(/maximum 100 characters/i)).toBeInTheDocument();
    });
  });

  it('shows password strength indicator', () => {
    render(<SignupForm />);

    const passwordInput = screen.getByLabelText(/^password/i);

    // Weak password
    fireEvent.change(passwordInput, { target: { value: 'weak1' } });
    expect(screen.getByText(/weak/i)).toBeInTheDocument();

    // Strong password
    fireEvent.change(passwordInput, { target: { value: 'StrongPass123!' } });
    expect(screen.getByText(/strong/i)).toBeInTheDocument();
  });

  it('submits form with valid data', async () => {
    const onSuccess = vi.fn();
    render(<SignupForm onSuccess={onSuccess} />);

    // Fill form with valid data
    fireEvent.change(screen.getByLabelText(/name/i), {
      target: { value: 'Test User' },
    });
    fireEvent.change(screen.getByLabelText(/email/i), {
      target: { value: 'test@example.com' },
    });
    fireEvent.change(screen.getByLabelText(/^password/i), {
      target: { value: 'TestPassword123!' },
    });

    // Submit form
    fireEvent.click(screen.getByRole('button', { name: /sign up/i }));

    // Should call onSuccess on successful signup
    await waitFor(() => {
      expect(onSuccess).toHaveBeenCalled();
    });
  });

  it('displays loading state during submission', async () => {
    render(<SignupForm />);

    // Fill form
    fireEvent.change(screen.getByLabelText(/name/i), {
      target: { value: 'Test User' },
    });
    fireEvent.change(screen.getByLabelText(/email/i), {
      target: { value: 'test@example.com' },
    });
    fireEvent.change(screen.getByLabelText(/^password/i), {
      target: { value: 'TestPassword123!' },
    });

    // Submit
    fireEvent.click(screen.getByRole('button', { name: /sign up/i }));

    // Should show loading state
    await waitFor(() => {
      expect(screen.getByText(/loading|signing up/i)).toBeInTheDocument();
    });
  });

  it('displays API error messages', async () => {
    const onError = vi.fn();
    render(<SignupForm onError={onError} />);

    // Fill form with duplicate email (simulated)
    fireEvent.change(screen.getByLabelText(/name/i), {
      target: { value: 'Test User' },
    });
    fireEvent.change(screen.getByLabelText(/email/i), {
      target: { value: 'duplicate@example.com' },
    });
    fireEvent.change(screen.getByLabelText(/^password/i), {
      target: { value: 'TestPassword123!' },
    });

    fireEvent.click(screen.getByRole('button', { name: /sign up/i }));

    // Should display error message
    await waitFor(() => {
      expect(screen.getByText(/email already/i)).toBeInTheDocument();
    });
  });

  it('disables submit button while loading', async () => {
    render(<SignupForm />);

    // Fill form
    fireEvent.change(screen.getByLabelText(/name/i), {
      target: { value: 'Test User' },
    });
    fireEvent.change(screen.getByLabelText(/email/i), {
      target: { value: 'test@example.com' },
    });
    fireEvent.change(screen.getByLabelText(/^password/i), {
      target: { value: 'TestPassword123!' },
    });

    const submitButton = screen.getByRole('button', { name: /sign up/i });
    fireEvent.click(submitButton);

    // Button should be disabled during submission
    await waitFor(() => {
      expect(submitButton).toBeDisabled();
    });
  });

  it('has link to login page', () => {
    render(<SignupForm />);

    const loginLink = screen.getByText(/already have an account/i);
    expect(loginLink).toBeInTheDocument();
    expect(loginLink.closest('a')).toHaveAttribute('href', '/login');
  });
});
