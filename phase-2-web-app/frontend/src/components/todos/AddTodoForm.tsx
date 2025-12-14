/**
 * AddTodoForm Component
 * Form for creating new todos
 */
'use client';

import React from 'react';
import { useForm } from 'react-hook-form';
import Button from '@/components/ui/Button';
import Input from '@/components/ui/Input';
import type { TodoFormData } from '@/lib/types';

interface AddTodoFormProps {
  onAdd: (description: string) => Promise<void>;
  loading?: boolean;
}

const AddTodoForm: React.FC<AddTodoFormProps> = ({ onAdd, loading = false }) => {
  const {
    register,
    handleSubmit,
    formState: { errors },
    reset,
  } = useForm<TodoFormData>();

  const onSubmit = async (data: TodoFormData) => {
    await onAdd(data.description);
    reset(); // Clear form after successful submission
  };

  return (
    <form onSubmit={handleSubmit(onSubmit)} className="flex gap-2">
      <div className="flex-1">
        <Input
          name="description"
          type="text"
          placeholder="What needs to be done?"
          error={errors.description?.message}
          disabled={loading}
          {...register('description', {
            required: 'Todo description is required',
            minLength: {
              value: 1,
              message: 'Todo cannot be empty',
            },
            maxLength: {
              value: 500,
              message: 'Todo must be maximum 500 characters',
            },
            validate: (value) =>
              value.trim().length > 0 || 'Todo cannot be empty',
          })}
        />
      </div>

      <Button
        type="submit"
        variant="primary"
        size="md"
        loading={loading}
        disabled={loading}
      >
        Add
      </Button>
    </form>
  );
};

export default AddTodoForm;
