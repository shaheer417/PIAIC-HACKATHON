/**
 * Navbar Component
 * Navigation bar with user profile and logout button
 */
'use client';

import React from 'react';
import { useRouter } from 'next/navigation';
import Link from 'next/link';
import Button from '@/components/ui/Button';
import { useAuthStore } from '@/store/authStore';

interface NavbarProps {
  className?: string;
}

const Navbar: React.FC<NavbarProps> = ({ className = '' }) => {
  const router = useRouter();
  const { user, isAuthenticated, logout } = useAuthStore();

  const handleLogout = () => {
    logout();
    router.push('/login');
  };

  if (!isAuthenticated || !user) {
    return null;
  }

  return (
    <nav className={`bg-white shadow-sm border-b border-gray-200 ${className}`}>
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex justify-between items-center h-16">
          {/* Logo/Brand */}
          <div className="flex items-center">
            <Link href="/todos" className="flex items-center">
              <span className="text-2xl font-bold text-primary-600">Todo</span>
              <span className="text-2xl font-light text-gray-700">App</span>
            </Link>
          </div>

          {/* User Info and Actions */}
          <div className="flex items-center gap-4">
            {/* User Name */}
            <div className="text-sm text-gray-700">
              <span className="hidden sm:inline">Welcome, </span>
              <span className="font-medium">{user.name}</span>
            </div>

            {/* Logout Button */}
            <Button
              onClick={handleLogout}
              variant="secondary"
              size="sm"
            >
              Logout
            </Button>
          </div>
        </div>
      </div>
    </nav>
  );
};

export default Navbar;
