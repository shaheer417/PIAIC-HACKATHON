/**
 * Card Component
 * Container component with shadow and rounded corners
 */
import React from 'react';
import type { CardProps } from '@/lib/types';

const Card: React.FC<CardProps> = ({ children, className = '' }) => {
  const baseStyles = 'bg-white rounded-lg shadow-md border border-gray-200';
  const combinedClassName = `${baseStyles} ${className}`;

  return <div className={combinedClassName}>{children}</div>;
};

export default Card;
