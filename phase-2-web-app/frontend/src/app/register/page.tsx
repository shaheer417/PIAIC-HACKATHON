/**
 * Register Page
 * User registration/signup page
 */
import React from 'react';
import type { Metadata } from 'next';
import SignupForm from '@/components/auth/SignupForm';

export const metadata: Metadata = {
  title: 'Sign Up - Phase 2 Todo App',
  description: 'Create a new account to manage your todos',
};

export default function RegisterPage() {
  return (
    <main className="min-h-screen flex items-center justify-center bg-gradient-to-br from-blue-50 to-indigo-100 p-4">
      <div className="w-full max-w-md">
        <SignupForm />
      </div>
    </main>
  );
}
