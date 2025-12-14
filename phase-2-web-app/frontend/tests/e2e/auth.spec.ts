/**
 * Authentication E2E Tests
 * Complete user flows for signup, login, and logout
 * TDD - Written before implementation
 */
import { test, expect } from '@playwright/test';

test.describe('User Registration Flow', () => {
  test.beforeEach(async ({ page }) => {
    await page.goto('/register');
  });

  test('should display registration page with all elements', async ({ page }) => {
    // Check page title
    await expect(page).toHaveTitle(/register|sign up/i);

    // Check form elements
    await expect(page.getByLabel(/name/i)).toBeVisible();
    await expect(page.getByLabel(/email/i)).toBeVisible();
    await expect(page.getByLabel(/password/i)).toBeVisible();
    await expect(page.getByRole('button', { name: /sign up/i })).toBeVisible();

    // Check link to login
    await expect(page.getByText(/already have an account/i)).toBeVisible();
  });

  test('should successfully register new user and redirect to login', async ({ page }) => {
    // Fill registration form
    await page.getByLabel(/name/i).fill('E2E Test User');
    await page.getByLabel(/email/i).fill(`e2e-${Date.now()}@example.com`);
    await page.getByLabel(/password/i).fill('TestPassword123!');

    // Submit form
    await page.getByRole('button', { name: /sign up/i }).click();

    // Should redirect to login page
    await expect(page).toHaveURL(/\/login/);

    // Should show success message
    await expect(page.getByText(/success|registered|created/i)).toBeVisible();
  });

  test('should show validation errors for empty fields', async ({ page }) => {
    // Try to submit empty form
    await page.getByRole('button', { name: /sign up/i }).click();

    // Should show validation errors
    await expect(page.getByText(/name is required/i)).toBeVisible();
    await expect(page.getByText(/email is required/i)).toBeVisible();
    await expect(page.getByText(/password is required/i)).toBeVisible();
  });

  test('should show error for invalid email format', async ({ page }) => {
    await page.getByLabel(/name/i).fill('Test User');
    await page.getByLabel(/email/i).fill('invalid-email');
    await page.getByLabel(/password/i).fill('TestPassword123!');

    await page.getByRole('button', { name: /sign up/i }).click();

    await expect(page.getByText(/invalid email/i)).toBeVisible();
  });

  test('should show error for weak password (too short)', async ({ page }) => {
    await page.getByLabel(/name/i).fill('Test User');
    await page.getByLabel(/email/i).fill('test@example.com');
    await page.getByLabel(/password/i).fill('weak');

    await page.getByRole('button', { name: /sign up/i }).click();

    await expect(page.getByText(/at least 8 characters/i)).toBeVisible();
  });

  test('should show error for password without letter', async ({ page }) => {
    await page.getByLabel(/name/i).fill('Test User');
    await page.getByLabel(/email/i).fill('test@example.com');
    await page.getByLabel(/password/i).fill('12345678');

    await page.getByRole('button', { name: /sign up/i }).click();

    await expect(page.getByText(/contain.*letter/i)).toBeVisible();
  });

  test('should show error for password without number', async ({ page }) => {
    await page.getByLabel(/name/i).fill('Test User');
    await page.getByLabel(/email/i).fill('test@example.com');
    await page.getByLabel(/password/i).fill('OnlyLetters');

    await page.getByRole('button', { name: /sign up/i }).click();

    await expect(page.getByText(/contain.*number/i)).toBeVisible();
  });

  test('should show password strength indicator', async ({ page }) => {
    const passwordInput = page.getByLabel(/password/i);

    // Weak password
    await passwordInput.fill('weak1');
    await expect(page.getByText(/weak/i)).toBeVisible();

    // Strong password
    await passwordInput.fill('StrongPassword123!');
    await expect(page.getByText(/strong/i)).toBeVisible();
  });

  test('should show error for duplicate email', async ({ page }) => {
    const email = `duplicate-${Date.now()}@example.com`;

    // Register first user
    await page.getByLabel(/name/i).fill('First User');
    await page.getByLabel(/email/i).fill(email);
    await page.getByLabel(/password/i).fill('TestPassword123!');
    await page.getByRole('button', { name: /sign up/i }).click();

    // Wait for redirect to login
    await expect(page).toHaveURL(/\/login/);

    // Go back to registration
    await page.goto('/register');

    // Try to register with same email
    await page.getByLabel(/name/i).fill('Second User');
    await page.getByLabel(/email/i).fill(email);
    await page.getByLabel(/password/i).fill('TestPassword123!');
    await page.getByRole('button', { name: /sign up/i }).click();

    // Should show error message
    await expect(page.getByText(/email.*already|already.*email/i)).toBeVisible();
  });

  test('should disable submit button while loading', async ({ page }) => {
    await page.getByLabel(/name/i).fill('Test User');
    await page.getByLabel(/email/i).fill(`loading-test-${Date.now()}@example.com`);
    await page.getByLabel(/password/i).fill('TestPassword123!');

    const submitButton = page.getByRole('button', { name: /sign up/i });
    await submitButton.click();

    // Button should be disabled during submission
    await expect(submitButton).toBeDisabled();
  });

  test('should navigate to login page when clicking login link', async ({ page }) => {
    await page.getByText(/already have an account/i).click();

    await expect(page).toHaveURL(/\/login/);
  });

  test('should trim whitespace from email', async ({ page }) => {
    await page.getByLabel(/name/i).fill('Test User');
    await page.getByLabel(/email/i).fill('  test@example.com  ');
    await page.getByLabel(/password/i).fill('TestPassword123!');

    await page.getByRole('button', { name: /sign up/i }).click();

    // Should accept trimmed email and redirect
    await expect(page).toHaveURL(/\/login/);
  });

  test('should be responsive on mobile viewport', async ({ page }) => {
    // Set mobile viewport
    await page.setViewportSize({ width: 375, height: 667 });

    // All elements should still be visible
    await expect(page.getByLabel(/name/i)).toBeVisible();
    await expect(page.getByLabel(/email/i)).toBeVisible();
    await expect(page.getByLabel(/password/i)).toBeVisible();
    await expect(page.getByRole('button', { name: /sign up/i })).toBeVisible();
  });
});
