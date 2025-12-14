# Phase 2 Todo App - Frontend

Next.js 14 frontend with TypeScript, Tailwind CSS, and Zustand state management.

## Tech Stack

- **Framework**: Next.js 14+ (App Router)
- **Language**: TypeScript 5.3+ (strict mode)
- **Styling**: Tailwind CSS 3.4+
- **State Management**: Zustand 4.4+
- **Forms**: React Hook Form 7.49+
- **HTTP Client**: Axios 1.6+
- **Component Testing**: Vitest + React Testing Library
- **E2E Testing**: Playwright
- **Code Quality**: ESLint + Prettier

## Project Structure

```
frontend/
├── src/
│   ├── app/                    # Next.js App Router
│   │   ├── layout.tsx          # Root layout
│   │   ├── page.tsx            # Home page
│   │   ├── globals.css         # Global styles
│   │   ├── login/
│   │   │   └── page.tsx        # Login page
│   │   ├── register/
│   │   │   └── page.tsx        # Register page
│   │   └── todos/
│   │       └── page.tsx        # Todos page (protected)
│   │
│   ├── components/
│   │   ├── ui/                 # Reusable UI components
│   │   │   ├── Button.tsx
│   │   │   ├── Input.tsx
│   │   │   ├── Card.tsx
│   │   │   └── LoadingSpinner.tsx
│   │   ├── auth/               # Authentication components
│   │   │   ├── LoginForm.tsx
│   │   │   ├── RegisterForm.tsx
│   │   │   └── ProtectedRoute.tsx
│   │   └── todos/              # Todo components
│   │       ├── TodoList.tsx
│   │       ├── TodoItem.tsx
│   │       ├── AddTodoForm.tsx
│   │       └── TodoFilter.tsx
│   │
│   ├── lib/                    # Utilities and services
│   │   ├── api.ts              # Axios API client
│   │   ├── auth.ts             # Auth utilities
│   │   └── types.ts            # TypeScript types
│   │
│   ├── hooks/                  # Custom React hooks
│   │   ├── useAuth.ts          # Authentication hook
│   │   ├── useTodos.ts         # Todos data hook
│   │   └── useLocalStorage.ts  # Persistent storage hook
│   │
│   └── store/                  # Zustand stores
│       ├── authStore.ts        # Auth state management
│       └── todoStore.ts        # Todo state management
│
├── tests/
│   ├── components/             # Component tests (Vitest)
│   │   ├── LoginForm.test.tsx
│   │   ├── TodoList.test.tsx
│   │   └── TodoItem.test.tsx
│   └── e2e/                    # E2E tests (Playwright)
│       ├── auth.spec.ts
│       └── todos.spec.ts
│
├── public/                     # Static assets
│   ├── favicon.ico
│   └── images/
│
├── package.json                # Dependencies and scripts
├── tsconfig.json               # TypeScript configuration
├── next.config.js              # Next.js configuration
├── tailwind.config.ts          # Tailwind configuration
├── vitest.config.ts            # Vitest configuration
├── playwright.config.ts        # Playwright configuration
├── .eslintrc.json              # ESLint configuration
├── .prettierrc                 # Prettier configuration
├── .env.local.example          # Environment variables template
└── Dockerfile                  # Docker image definition
```

## Setup

### Local Development

1. **Install dependencies**
   ```bash
   npm install
   ```

2. **Set up environment variables**
   ```bash
   cp .env.local.example .env.local
   # Edit .env.local with your API URL
   ```

3. **Start development server**
   ```bash
   npm run dev
   ```

4. **Open browser**
   - Navigate to http://localhost:3000

### Docker Development

```bash
# From project root
docker-compose up
```

## Available Scripts

```bash
# Development
npm run dev          # Start development server
npm run build        # Build for production
npm run start        # Start production server

# Testing
npm test             # Run component tests
npm run test:watch   # Run tests in watch mode
npm run test:coverage # Run tests with coverage
npm run e2e          # Run E2E tests
npm run e2e:ui       # Run E2E tests with UI

# Code Quality
npm run lint         # Lint code
npm run lint:fix     # Fix linting issues
npm run format       # Format code with Prettier
npm run type-check   # TypeScript type checking
```

## Pages

### Home Page (`/`)

Landing page with app introduction and links to login/register.

**Components Used:**
- Layout wrapper
- Navigation links
- Feature highlights

### Login Page (`/login`)

User authentication page.

**Components:**
- `LoginForm`: Email/password form with validation
- Error handling for invalid credentials
- Redirect to `/todos` on success

**State Management:**
- `authStore`: Manages authentication state
- Stores JWT token in localStorage
- Updates user profile

### Register Page (`/register`)

New user registration page.

**Components:**
- `RegisterForm`: Email/password/name form with validation
- Password strength indicator
- Success redirect to `/login`

**Validation:**
- Email format validation
- Password complexity requirements (8+ chars)
- Name length validation (1-100 chars)

### Todos Page (`/todos`)

Protected page displaying user's todo list.

**Components:**
- `TodoList`: Main list container
- `TodoItem`: Individual todo with actions
- `AddTodoForm`: Create new todo
- `TodoFilter`: Filter by status (all/pending/completed)

**State Management:**
- `todoStore`: Manages todos state
- Optimistic updates for better UX
- Automatic refresh on actions

**Features:**
- View all todos
- Add new todo
- Mark todo as complete/incomplete
- Edit todo text
- Delete todo
- Filter by status
- Responsive grid layout

## Components

### UI Components

#### Button

```tsx
<Button
  variant="primary" // primary | secondary | danger
  size="md"         // sm | md | lg
  loading={false}
  disabled={false}
  onClick={() => {}}
>
  Click Me
</Button>
```

#### Input

```tsx
<Input
  type="text"
  placeholder="Enter text..."
  value={value}
  onChange={(e) => setValue(e.target.value)}
  error="Validation error message"
  required
/>
```

#### Card

```tsx
<Card className="p-4">
  <h2>Card Title</h2>
  <p>Card content</p>
</Card>
```

### Auth Components

#### LoginForm

```tsx
<LoginForm
  onSuccess={() => router.push('/todos')}
  onError={(error) => console.error(error)}
/>
```

Features:
- Email/password validation
- Error message display
- Loading state
- Redirect on success

#### ProtectedRoute

```tsx
<ProtectedRoute>
  <TodosPage />
</ProtectedRoute>
```

Features:
- Checks authentication status
- Redirects to `/login` if not authenticated
- Shows loading spinner during check

### Todo Components

#### TodoList

```tsx
<TodoList
  todos={todos}
  onToggle={handleToggle}
  onDelete={handleDelete}
  onEdit={handleEdit}
/>
```

Features:
- Renders list of todos
- Empty state message
- Loading state
- Error handling

#### TodoItem

```tsx
<TodoItem
  todo={todo}
  onToggle={() => handleToggle(todo.id)}
  onDelete={() => handleDelete(todo.id)}
  onEdit={(text) => handleEdit(todo.id, text)}
/>
```

Features:
- Checkbox to toggle completion
- Inline editing
- Delete button
- Timestamp display
- Status styling

## State Management

### Auth Store

```typescript
interface AuthState {
  user: User | null;
  token: string | null;
  isAuthenticated: boolean;
  login: (email: string, password: string) => Promise<void>;
  register: (email: string, password: string, name: string) => Promise<void>;
  logout: () => void;
  checkAuth: () => Promise<void>;
}

// Usage
const { user, login, logout } = useAuthStore();
```

### Todo Store

```typescript
interface TodoState {
  todos: Todo[];
  loading: boolean;
  error: string | null;
  fetchTodos: () => Promise<void>;
  addTodo: (text: string) => Promise<void>;
  toggleTodo: (id: number) => Promise<void>;
  updateTodo: (id: number, text: string) => Promise<void>;
  deleteTodo: (id: number) => Promise<void>;
  filterTodos: (status: 'all' | 'pending' | 'completed') => Todo[];
}

// Usage
const { todos, addTodo, loading } = useTodoStore();
```

## API Client

```typescript
// src/lib/api.ts
import axios from 'axios';

const api = axios.create({
  baseURL: process.env.NEXT_PUBLIC_API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Request interceptor - add auth token
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// Response interceptor - handle errors
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      // Redirect to login
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

export default api;
```

## Custom Hooks

### useAuth

```typescript
export function useAuth() {
  const { user, isAuthenticated, checkAuth } = useAuthStore();

  useEffect(() => {
    checkAuth();
  }, []);

  return { user, isAuthenticated };
}
```

### useTodos

```typescript
export function useTodos() {
  const { todos, loading, error, fetchTodos } = useTodoStore();

  useEffect(() => {
    fetchTodos();
  }, []);

  return { todos, loading, error, refetch: fetchTodos };
}
```

## Testing

### Component Tests (Vitest)

```typescript
// tests/components/LoginForm.test.tsx
import { render, screen, fireEvent } from '@testing-library/react';
import { describe, it, expect, vi } from 'vitest';
import LoginForm from '@/components/auth/LoginForm';

describe('LoginForm', () => {
  it('renders login form', () => {
    render(<LoginForm />);
    expect(screen.getByLabelText(/email/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/password/i)).toBeInTheDocument();
  });

  it('validates email format', async () => {
    render(<LoginForm />);
    const emailInput = screen.getByLabelText(/email/i);
    fireEvent.change(emailInput, { target: { value: 'invalid' } });
    fireEvent.blur(emailInput);
    expect(await screen.findByText(/invalid email/i)).toBeInTheDocument();
  });

  it('submits form with valid data', async () => {
    const onSuccess = vi.fn();
    render(<LoginForm onSuccess={onSuccess} />);

    fireEvent.change(screen.getByLabelText(/email/i), {
      target: { value: 'test@example.com' }
    });
    fireEvent.change(screen.getByLabelText(/password/i), {
      target: { value: 'password123' }
    });
    fireEvent.click(screen.getByRole('button', { name: /login/i }));

    await waitFor(() => expect(onSuccess).toHaveBeenCalled());
  });
});
```

### E2E Tests (Playwright)

```typescript
// tests/e2e/auth.spec.ts
import { test, expect } from '@playwright/test';

test.describe('Authentication', () => {
  test('should register and login successfully', async ({ page }) => {
    // Register
    await page.goto('/register');
    await page.fill('[name="name"]', 'Test User');
    await page.fill('[name="email"]', 'test@example.com');
    await page.fill('[name="password"]', 'password123');
    await page.click('button[type="submit"]');
    await expect(page).toHaveURL('/login');

    // Login
    await page.fill('[name="email"]', 'test@example.com');
    await page.fill('[name="password"]', 'password123');
    await page.click('button[type="submit"]');
    await expect(page).toHaveURL('/todos');
  });

  test('should show error for invalid credentials', async ({ page }) => {
    await page.goto('/login');
    await page.fill('[name="email"]', 'wrong@example.com');
    await page.fill('[name="password"]', 'wrongpassword');
    await page.click('button[type="submit"]');
    await expect(page.locator('text=/invalid credentials/i')).toBeVisible();
  });
});
```

## Styling with Tailwind

### Custom Theme

```typescript
// tailwind.config.ts
const config: Config = {
  theme: {
    extend: {
      colors: {
        primary: {
          50: '#eff6ff',
          500: '#3b82f6',
          600: '#2563eb',
          700: '#1d4ed8',
        },
        success: '#10b981',
        error: '#ef4444',
      },
      screens: {
        'xs': '320px',
        'sm': '640px',
        'md': '768px',
        'lg': '1024px',
        'xl': '1280px',
      },
    },
  },
};
```

### Responsive Design

```tsx
<div className="
  grid
  grid-cols-1      /* Mobile: 1 column */
  sm:grid-cols-2   /* Tablet: 2 columns */
  lg:grid-cols-3   /* Desktop: 3 columns */
  gap-4
  p-4
">
  {/* Content */}
</div>
```

## Environment Variables

```bash
# .env.local
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_ENVIRONMENT=development
```

**Note**: Variables prefixed with `NEXT_PUBLIC_` are exposed to the browser.

## Performance Optimization

1. **Code Splitting**
   - Automatic route-based splitting with Next.js App Router
   - Dynamic imports for large components

2. **Image Optimization**
   - Use Next.js `<Image>` component
   - Automatic format optimization (WebP)
   - Lazy loading by default

3. **Caching**
   - API response caching
   - Static page generation where possible
   - Browser caching for assets

4. **Bundle Analysis**
   ```bash
   npm run build
   npm run analyze
   ```

## Accessibility

- Semantic HTML elements
- ARIA labels for interactive elements
- Keyboard navigation support
- Focus management
- Screen reader friendly
- Color contrast compliance (WCAG AA)

## Browser Support

- Chrome (latest 2 versions)
- Firefox (latest 2 versions)
- Safari (latest 2 versions)
- Edge (latest 2 versions)
- Mobile browsers (iOS Safari, Chrome Mobile)

## Deployment

### Vercel (Recommended)

1. **Connect GitHub repository**
   ```bash
   # Install Vercel CLI
   npm i -g vercel

   # Deploy
   vercel
   ```

2. **Configure project**
   - Build command: `npm run build`
   - Output directory: `.next`
   - Install command: `npm install`

3. **Set environment variables**
   - `NEXT_PUBLIC_API_URL`: Production API URL
   - `NEXT_PUBLIC_ENVIRONMENT`: `production`

4. **Deploy**
   - Automatic deployments on git push
   - Preview deployments for PRs
   - Production deployment on main branch

### Other Platforms

- **Netlify**: Configure build command and environment variables
- **Railway**: Use Dockerfile for deployment
- **Custom Server**: `npm run build && npm run start`

## Troubleshooting

### "Module not found" errors

```bash
# Clear cache and reinstall
rm -rf node_modules .next
npm install
```

### Environment variables not working

- Ensure variables are prefixed with `NEXT_PUBLIC_`
- Restart dev server after changing `.env.local`
- Check variables are not in `.gitignore`

### Build errors

```bash
# Type check
npm run type-check

# Lint check
npm run lint

# Clear Next.js cache
rm -rf .next
```

## Contributing

1. Follow TypeScript best practices
2. Write tests for new components
3. Ensure accessibility standards
4. Use Prettier for formatting
5. Run linter before committing

## License

MIT License

---

**Phase 2 Frontend - Built with Next.js**
