/**
 * SignupForm Component
 * User registration form with validation and password strength indicator
 */
'use client';

import React, { useState } from 'react';
import { useForm } from 'react-hook-form';
import { useRouter } from 'next/navigation';
import Link from 'next/link';
import Button from '@/components/ui/Button';
import Input from '@/components/ui/Input';
import Card from '@/components/ui/Card';
import { useAuthStore } from '@/store/authStore';
import type { RegisterFormData } from '@/lib/types';

interface SignupFormProps {
  onSuccess?: () => void;
  onError?: (error: string) => void;
}

const SignupForm: React.FC<SignupFormProps> = ({ onSuccess, onError }) => {
  const router = useRouter();
  const { register: registerUser, loading, error, clearError } = useAuthStore();
  const [passwordStrength, setPasswordStrength] = useState<'weak' | 'medium' | 'strong'>('weak');

  const {
    register,
    handleSubmit,
    formState: { errors },
    watch,
  } = useForm<RegisterFormData>();

  // Watch password field for strength indicator
  const password = watch('password', '');

  // Calculate password strength
  React.useEffect(() => {
    if (!password) {
      setPasswordStrength('weak');
      return;
    }

    let strength = 0;
    if (password.length >= 8) strength++;
    if (password.length >= 12) strength++;
    if (/[a-z]/.test(password) && /[A-Z]/.test(password)) strength++;
    if (/\d/.test(password)) strength++;
    if (/[^a-zA-Z0-9]/.test(password)) strength++;

    if (strength <= 2) setPasswordStrength('weak');
    else if (strength <= 4) setPasswordStrength('medium');
    else setPasswordStrength('strong');
  }, [password]);

  const onSubmit = async (data: RegisterFormData) => {
    clearError();

    try {
      await registerUser(data);

      if (onSuccess) {
        onSuccess();
      } else {
        // Redirect to login page on success
        router.push('/login?registered=true');
      }
    } catch (err) {
      if (onError) {
        onError(error || 'Registration failed');
      }
      // Error is already set in authStore
    }
  };

  return (
    <Card className="w-full max-w-md p-8">
      <div className="mb-6">
        <h2 className="text-2xl font-bold text-gray-900">Create Account</h2>
        <p className="mt-2 text-sm text-gray-600">Sign up to get started</p>
      </div>

      <form onSubmit={handleSubmit(onSubmit)} className="space-y-4">
        {/* Name Field */}
        <Input
          label="Name"
          name="name"
          type="text"
          placeholder="Enter your name"
          error={errors.name?.message}
          required
          {...register('name', {
            required: 'Name is required',
            minLength: {
              value: 1,
              message: 'Name cannot be empty',
            },
            maxLength: {
              value: 100,
              message: 'Name must be maximum 100 characters',
            },
            validate: (value) =>
              value.trim().length > 0 || 'Name cannot be empty',
          })}
        />

        {/* Email Field */}
        <Input
          label="Email"
          name="email"
          type="email"
          placeholder="Enter your email"
          error={errors.email?.message}
          required
          {...register('email', {
            required: 'Email is required',
            pattern: {
              value: /^[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}$/i,
              message: 'Invalid email address',
            },
          })}
        />

        {/* Password Field */}
        <div>
          <Input
            label="Password"
            name="password"
            type="password"
            placeholder="Enter your password"
            error={errors.password?.message}
            required
            {...register('password', {
              required: 'Password is required',
              minLength: {
                value: 8,
                message: 'Password must be at least 8 characters long',
              },
              validate: {
                hasLetter: (value) =>
                  /[a-zA-Z]/.test(value) || 'Password must contain at least one letter',
                hasNumber: (value) =>
                  /\d/.test(value) || 'Password must contain at least one number',
              },
            })}
          />

          {/* Password Strength Indicator */}
          {password && (
            <div className="mt-2">
              <div className="flex items-center gap-2">
                <div className="flex-1 h-2 bg-gray-200 rounded-full overflow-hidden">
                  <div
                    className={`h-full transition-all duration-300 ${
                      passwordStrength === 'weak'
                        ? 'w-1/3 bg-red-500'
                        : passwordStrength === 'medium'
                        ? 'w-2/3 bg-yellow-500'
                        : 'w-full bg-green-500'
                    }`}
                  />
                </div>
                <span
                  className={`text-sm font-medium ${
                    passwordStrength === 'weak'
                      ? 'text-red-600'
                      : passwordStrength === 'medium'
                      ? 'text-yellow-600'
                      : 'text-green-600'
                  }`}
                >
                  {passwordStrength.charAt(0).toUpperCase() + passwordStrength.slice(1)}
                </span>
              </div>
            </div>
          )}
        </div>

        {/* Error Message */}
        {error && (
          <div className="p-3 bg-red-50 border border-red-200 rounded-lg">
            <p className="text-sm text-red-600">{error}</p>
          </div>
        )}

        {/* Submit Button */}
        <Button
          type="submit"
          variant="primary"
          size="lg"
          loading={loading}
          disabled={loading}
          className="w-full"
        >
          {loading ? 'Signing Up...' : 'Sign Up'}
        </Button>

        {/* Login Link */}
        <div className="text-center text-sm text-gray-600">
          Already have an account?{' '}
          <Link href="/login" className="text-primary-600 hover:text-primary-700 font-medium">
            Log in
          </Link>
        </div>
      </form>
    </Card>
  );
};

export default SignupForm;
