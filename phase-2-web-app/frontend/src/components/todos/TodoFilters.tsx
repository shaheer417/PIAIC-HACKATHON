/**
 * TodoFilters Component
 * Filter tabs for todos (All, Pending, Completed)
 */
'use client';

import React from 'react';
import type { TodoFilter } from '@/lib/types';

interface TodoFiltersProps {
  currentFilter: TodoFilter;
  onFilterChange: (filter: TodoFilter) => void;
  counts?: {
    all: number;
    pending: number;
    completed: number;
  };
}

const TodoFilters: React.FC<TodoFiltersProps> = ({
  currentFilter,
  onFilterChange,
  counts,
}) => {
  const filters: { value: TodoFilter; label: string }[] = [
    { value: 'all', label: 'All' },
    { value: 'pending', label: 'Pending' },
    { value: 'completed', label: 'Completed' },
  ];

  return (
    <div className="flex gap-1 border-b border-gray-200">
      {filters.map((filter) => {
        const isActive = currentFilter === filter.value;
        const count = counts ? counts[filter.value] : undefined;

        return (
          <button
            key={filter.value}
            onClick={() => onFilterChange(filter.value)}
            className={`
              px-4 py-2 text-sm font-medium border-b-2 transition-colors
              ${
                isActive
                  ? 'border-primary-600 text-primary-600'
                  : 'border-transparent text-gray-600 hover:text-gray-900 hover:border-gray-300'
              }
            `}
          >
            {filter.label}
            {count !== undefined && (
              <span
                className={`ml-2 px-2 py-0.5 text-xs rounded-full ${
                  isActive
                    ? 'bg-primary-100 text-primary-700'
                    : 'bg-gray-100 text-gray-600'
                }`}
              >
                {count}
              </span>
            )}
          </button>
        );
      })}
    </div>
  );
};

export default TodoFilters;
