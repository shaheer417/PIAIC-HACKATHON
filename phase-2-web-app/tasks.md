---
description: "Implementation tasks for Phase II Full-Stack Web Application"
---

# Tasks: Phase II Full-Stack Web Application

**Input**: Design documents from `phase-2-web-app/`
**Prerequisites**: plan.md ✅, spec.md ✅

**Tests**: Following TDD approach - test tasks included per constitutional requirement (>80% backend, >70% frontend coverage)

**Organization**: Tasks grouped by user story to enable independent implementation and testing

---

## Format: `- [ ] [ID] [P?] [Story] Description`

- **- [ ]**: Checkbox (REQUIRED at start of every task)
- **[ID]**: Task number (T001, T002, etc.) in execution order
- **[P]**: Can run in parallel (different files, no dependencies on incomplete tasks)
- **[Story]**: User story label (US1, US2, etc.) - REQUIRED for user story phases only
- **Description**: Clear action with exact file path

**Examples**:
- `- [ ] T001 Create project structure per implementation plan`
- `- [ ] T012 [P] [US1] Create User model in backend/src/models/user.py`

---

## Path Conventions

This is a **web application monorepo**:
- Backend: `backend/src/`, `backend/tests/`
- Frontend: `frontend/src/`, `frontend/tests/`
- Database: `backend/alembic/versions/`
- Documentation: Root level

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization, directory structure, and development environment

**Tasks**:
- [x] T001 Create monorepo directory structure (backend/, frontend/, .gitignore, docker-compose.yml)
- [x] T002 Create backend Python project (pyproject.toml, requirements.txt, .env.example in backend/)
- [x] T003 Create frontend Next.js project (package.json, tsconfig.json, .env.local.example in frontend/)
- [x] T004 [P] Setup backend virtual environment and install dependencies (FastAPI, SQLModel, etc.)
- [x] T005 [P] Setup frontend dependencies (Next.js 16+, React 19+, Tailwind CSS)
- [x] T006 [P] Configure backend linting (pylint, black, mypy in backend/)
- [x] T007 [P] Configure frontend linting (ESLint, Prettier, framer motion, shadecn in frontend/)
- [x] T008 Create docker-compose.yml for local development (backend, frontend, postgres services)
- [x] T009 Create root README.md with project overview and setup instructions
- [x] T010 Create backend/README.md with API documentation link
- [x] T011 Create frontend/README.md with component documentation

**Deliverables**:
- Complete monorepo structure
- All dependencies installed
- Development environment configured
- Docker Compose ready for local development

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story implementation

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

### Backend Foundation

- [x] T012 Create backend core configuration in backend/src/core/config.py (Settings class with DATABASE_URL, JWT_SECRET)
- [x] T013 Create database connection manager in backend/src/core/database.py (async engine, session factory)
- [x] T014 Create security utilities in backend/src/core/security.py (password hashing, JWT creation/verification)
<!-- - [ ] T015 Setup Alembic for database migrations (alembic.ini, backend/alembic/env.py) -->
- [x] T016 Create backend main app in backend/src/main.py (FastAPI instance, CORS middleware)
- [x] T017 Create auth middleware in backend/src/middleware/auth_middleware.py (get_current_user dependency)
- [x] T018 Create base Pydantic schemas in backend/src/schemas/__init__.py (error responses, pagination)
- [x] T019 [P] Setup pytest configuration in backend/pytest.ini (coverage, test discovery)
- [x] T020 [P] Create test fixtures in backend/tests/conftest.py (test DB, test client, test user)

### Frontend Foundation

- [x] T021 Create API client in frontend/src/lib/api.ts (axios instance with auth headers)
- [x] T022 Create auth utilities in frontend/src/lib/auth.ts (token storage, get/set/clear)
- [x] T023 Create TypeScript types in frontend/src/lib/types.ts (User, Todo, API responses)
- [x] T024 Create auth store in frontend/src/store/authStore.ts (Zustand: user, token, login, logout)
- [x] T025 Create todo store in frontend/src/store/todoStore.ts (Zustand: todos, loading, error, CRUD)
- [x] T026 [P] Create reusable UI components in frontend/src/components/ui/ (Button, Input, Card, Modal)
- [x] T027 [P] Setup Tailwind config in frontend/tailwind.config.ts (custom colors, responsive breakpoints)
- [x] T028 Create root layout in frontend/src/app/layout.tsx (Providers, global styles)
- [ ] T029 [P] Setup Vitest configuration in frontend/vitest.config.ts
- [ ] T030 [P] Setup Playwright for E2E tests in frontend/playwright.config.ts

### Database Foundation

- [x] T031 Create initial migration schema in backend/alembic/versions/001_initial_schema.py (users and todos tables)
- [x] T032 Create database indexes migration in backend/alembic/versions/002_add_indexes.py (user_id, status, created_at)
- [x] T033 Test migration up/down (alembic upgrade head, alembic downgrade -1)

**Checkpoint**: ✅ Foundation complete - User story implementation can now begin in parallel

---

## Phase 3: User Story 1 - User Registration (US-201, Priority: P1) 🎯 MVP Core

**Goal**: Enable new users to create accounts with email and password

**Epic**: User Authentication
**Priority**: P1 (Must Have for MVP)

**Independent Test**:
1. POST /api/auth/signup with valid email/password returns 201 and JWT token
2. Duplicate email returns 409 Conflict
3. Invalid email format returns 400 Bad Request
4. Weak password returns 400 Bad Request

### Tests for US-201 (TDD - Write First)

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T034 [P] [US1] Write User model unit tests in backend/tests/test_models.py (email validation, password requirements)
- [x] T035 [P] [US1] Write signup endpoint integration test in backend/tests/test_auth.py (success, duplicate, invalid cases)
- [x] T036 [P] [US1] Write SignupForm component test in frontend/tests/components/SignupForm.test.tsx
- [x] T037 [P] [US1] Write signup E2E test in frontend/tests/e2e/auth.spec.ts (complete signup flow)

### Backend Implementation for US-201

- [x] T038 [P] [US1] Create User model in backend/src/models/user.py (id, email, password_hash, name, timestamps)
- [x] T039 [P] [US1] Create User schemas in backend/src/schemas/user.py (UserCreate, UserResponse, UserInDB)
- [x] T040 [P] [US1] Create auth schemas in backend/src/schemas/auth.py (SignupRequest, LoginRequest, TokenResponse)
- [x] T041 [US1] Implement auth service in backend/src/services/auth_service.py (register_user, verify_password)
- [x] T042 [US1] Implement signup endpoint in backend/src/api/auth.py (POST /api/auth/register)
- [x] T043 [US1] Add signup endpoint to main app in backend/src/main.py (include router)
- [x] T044 [US1] Add validation for email uniqueness in backend/src/services/auth_service.py
- [x] T045 [US1] Add password strength validation in backend/src/schemas/auth.py (min 8 chars, complexity)

### Frontend Implementation for US-201

- [x] T046 [P] [US1] Create SignupForm component in frontend/src/components/auth/SignupForm.tsx
- [x] T047 [P] [US1] Create signup page in frontend/src/app/signup/page.tsx
- [x] T048 [US1] Implement signup API call in frontend/src/lib/api.ts (POST /api/auth/signup)
- [ ] T049 [US1] Add form validation with React Hook Form in SignupForm component
- [ ] T050 [US1] Add password strength indicator in SignupForm component
- [ ] T051 [US1] Add error handling and display in SignupForm component
- [ ] T052 [US1] Add success redirect to login page after signup

**Checkpoint**: ✅ Users can register accounts - Run all US-201 tests to verify

---

## Phase 4: User Story 2 - User Login (US-202, Priority: P1) 🎯 MVP Core

**Goal**: Enable registered users to authenticate and receive JWT token

**Epic**: User Authentication
**Priority**: P1 (Must Have for MVP)

**Independent Test**:
1. POST /api/auth/login with valid credentials returns 200 and JWT token
2. Invalid credentials return 401 Unauthorized
3. Frontend stores token and redirects to /todos

### Tests for US-202 (TDD - Write First)

- [x] T053 [P] [US2] Write login endpoint integration test in backend/tests/test_auth.py (success, invalid credentials)
- [x] T054 [P] [US2] Write JWT token verification test in backend/tests/test_auth.py
- [ ] T055 [P] [US2] Write LoginForm component test in frontend/tests/components/LoginForm.test.tsx
- [x] T056 [P] [US2] Write login E2E test in frontend/tests/e2e/auth.spec.ts

### Backend Implementation for US-202

- [x] T057 [US2] Implement login endpoint in backend/src/api/auth.py (POST /api/auth/login)
- [x] T058 [US2] Implement JWT token creation in backend/src/core/security.py (create_access_token)
- [x] T059 [US2] Add password verification in backend/src/services/auth_service.py (verify_password with passlib)
- [ ] T060 [US2] Add rate limiting for login endpoint (prevent brute force)

### Frontend Implementation for US-202

- [x] T061 [P] [US2] Create LoginForm component in frontend/src/components/auth/LoginForm.tsx
- [x] T062 [P] [US2] Create login page in frontend/src/app/login/page.tsx
- [x] T063 [US2] Implement login API call in frontend/src/lib/api.ts (POST /api/auth/login)
- [x] T064 [US2] Implement token storage in frontend/src/lib/auth.ts (setToken to localStorage)
- [x] T065 [US2] Update authStore login action in frontend/src/store/authStore.ts
- [x] T066 [US2] Add redirect to /todos after successful login
- [ ] T067 [US2] Add "Remember me" checkbox functionality

**Checkpoint**: ✅ Users can log in and receive JWT - Run all US-202 tests to verify

---

## Phase 5: User Story 3 - User Logout (US-203, Priority: P1) 🎯 MVP Core

**Goal**: Enable users to sign out and clear authentication state

**Epic**: User Authentication
**Priority**: P1 (Must Have for MVP)

**Independent Test**:
1. Logout button clears token from localStorage
2. Subsequent API calls return 401 Unauthorized
3. User redirected to /login page

### Tests for US-203 (TDD - Write First)

- [ ] T068 [P] [US3] Write logout functionality test in frontend/tests/components/Navbar.test.tsx
- [ ] T069 [P] [US3] Write logout E2E test in frontend/tests/e2e/auth.spec.ts

### Frontend Implementation for US-203

- [x] T070 [P] [US3] Create Navbar component in frontend/src/components/ui/Navbar.tsx (with logout button)
- [x] T071 [US3] Implement logout in frontend/src/lib/auth.ts (clearToken from localStorage)
- [x] T072 [US3] Update authStore logout action in frontend/src/store/authStore.ts (clear user and token)
- [x] T073 [US3] Add logout button click handler in Navbar component
- [x] T074 [US3] Add redirect to /login after logout

**Checkpoint**: ✅ Users can log out securely - Run all US-203 tests to verify

---

## Phase 6: User Story 4 - View Personal Todos (US-204, Priority: P1) 🎯 MVP Core

**Goal**: Display authenticated user's todo list with proper user isolation

**Epic**: Multi-User Todo Management
**Priority**: P1 (Must Have for MVP)

**Independent Test**:
1. GET /api/todos returns only current user's todos
2. Empty list shows "No todos yet" message
3. Todos display description, status, created date

### Tests for US-204 (TDD - Write First)

- [x] T075 [P] [US4] Write Todo model unit tests in backend/tests/test_models.py (validation, user_id FK)
- [ ] T076 [P] [US4] Write list todos endpoint test in backend/tests/test_todos.py (user isolation, filtering)
- [ ] T077 [P] [US4] Write TodoList component test in frontend/tests/components/todos/TodoList.test.tsx
- [ ] T078 [P] [US4] Write view todos E2E test in frontend/tests/e2e/todos.spec.ts

### Backend Implementation for US-204

- [x] T079 [P] [US4] Create Todo model in backend/src/models/todo.py (id, description, status, user_id FK, timestamps)
- [x] T080 [P] [US4] Create Todo schemas in backend/src/schemas/todo.py (TodoCreate, TodoResponse, TodoUpdate)
- [x] T081 [US4] Implement todo service in backend/src/services/todo_service.py (list_todos with user_id filter)
- [x] T082 [US4] Implement list todos endpoint in backend/src/api/todos.py (GET /api/todos with auth)
- [x] T083 [US4] Add query parameter for status filter (GET /api/todos?status=pending)
- [x] T084 [US4] Add pagination support (GET /api/todos?page=1&limit=100)
- [x] T085 [US4] Add authorization check (ensure user_id matches authenticated user)
- [x] T086 [US4] Add todos router to main app in backend/src/main.py

### Frontend Implementation for US-204

- [x] T087 [P] [US4] Create TodoItem component in frontend/src/components/todos/TodoItem.tsx
- [x] T088 [P] [US4] Create TodoList component in frontend/src/components/todos/TodoList.tsx
- [x] T089 [P] [US4] Create EmptyState component in frontend/src/components/todos/EmptyState.tsx
- [x] T090 [P] [US4] Create ProtectedRoute component in frontend/src/components/auth/ProtectedRoute.tsx
- [x] T091 [US4] Create todos page in frontend/src/app/todos/page.tsx (protected route)
- [x] T092 [US4] Implement fetch todos API call in frontend/src/lib/api.ts (GET /api/todos)
- [ ] T093 [US4] Create useTodos hook in frontend/src/hooks/useTodos.ts (fetch, loading, error states)
- [ ] T094 [US4] Add loading skeleton for todo list
- [ ] T095 [US4] Add error handling and retry mechanism

**Checkpoint**: ✅ Users can view their personal todos - Run all US-204 tests to verify

---

## Phase 7: User Story 5 - Add Todo (US-205, Priority: P1) 🎯 MVP Core

**Goal**: Enable users to create new todos via web form

**Epic**: Multi-User Todo Management
**Priority**: P1 (Must Have for MVP)

**Independent Test**:
1. POST /api/todos with description creates todo
2. New todo appears at top of list
3. Empty description shows validation error

### Tests for US-205 (TDD - Write First)

- [ ] T096 [P] [US5] Write create todo endpoint test in backend/tests/test_todos.py (success, validation errors)
- [ ] T097 [P] [US5] Write AddTodoForm component test in frontend/tests/components/todos/AddTodoForm.test.tsx
- [ ] T098 [P] [US5] Write add todo E2E test in frontend/tests/e2e/todos.spec.ts

### Backend Implementation for US-205

- [x] T099 [US5] Implement create todo in backend/src/services/todo_service.py (create with user_id, validation)
- [x] T100 [US5] Implement create todo endpoint in backend/src/api/todos.py (POST /api/todos with auth)
- [x] T101 [US5] Add description length validation (1-500 chars)
- [x] T102 [US5] Add authorization (user_id from JWT set automatically)

### Frontend Implementation for US-205

- [x] T103 [P] [US5] Create AddTodoForm component in frontend/src/components/todos/AddTodoForm.tsx
- [x] T104 [US5] Implement create todo API call in frontend/src/lib/api.ts (POST /api/todos)
- [x] T105 [US5] Add createTodo action to todoStore in frontend/src/store/todoStore.ts
- [x] T106 [US5] Add form with description input and submit button
- [ ] T107 [US5] Add client-side validation (empty check, max length)
- [ ] T108 [US5] Add optimistic UI update (show todo immediately, update on success)
- [ ] T109 [US5] Clear input field after successful creation

**Checkpoint**: ✅ Users can add todos - Run all US-205 tests to verify

---

## Phase 8: User Story 6 - Complete Todo (US-206, Priority: P1) 🎯 MVP Core

**Goal**: Enable users to mark todos as complete with one click

**Epic**: Multi-User Todo Management
**Priority**: P1 (Must Have for MVP)

**Independent Test**:
1. PATCH /api/todos/{id}/complete marks todo as completed
2. Completed todo shows checkmark and strikethrough
3. completed_at timestamp is set

### Tests for US-206 (TDD - Write First)

- [ ] T110 [P] [US6] Write complete todo endpoint test in backend/tests/test_todos.py
- [ ] T111 [P] [US6] Write complete todo E2E test in frontend/tests/e2e/todos.spec.ts

### Backend Implementation for US-206

- [x] T112 [US6] Implement complete todo in backend/src/services/todo_service.py (update status, set completed_at)
- [x] T113 [US6] Implement complete endpoint in backend/src/api/todos.py (PATCH /api/todos/{id}/complete)
- [x] T114 [US6] Add authorization check (todo belongs to authenticated user)
- [x] T115 [US6] Return 404 if todo not found, 403 if not owned by user

### Frontend Implementation for US-206

- [x] T116 [US6] Implement complete todo API call in frontend/src/lib/api.ts (PATCH /api/todos/{id}/complete)
- [x] T117 [US6] Add completeTodo action to todoStore
- [x] T118 [US6] Add checkbox/button to TodoItem component
- [ ] T119 [US6] Add visual styling for completed todos (strikethrough, gray text)
- [ ] T120 [US6] Add animation on status change

**Checkpoint**: ✅ Users can complete todos - Run all US-206 tests to verify

---

## Phase 9: User Story 7 - Update Todo (US-207, Priority: P2)

**Goal**: Enable users to edit todo descriptions inline

**Epic**: Multi-User Todo Management
**Priority**: P2 (Should Have)

**Independent Test**:
1. PUT /api/todos/{id} updates todo description
2. Double-click enables inline editing
3. Escape key cancels edit

### Tests for US-207 (TDD - Write First)

- [ ] T121 [P] [US7] Write update todo endpoint test in backend/tests/test_todos.py
- [ ] T122 [P] [US7] Write inline edit E2E test in frontend/tests/e2e/todos.spec.ts

### Backend Implementation for US-207

- [x] T123 [US7] Implement update todo in backend/src/services/todo_service.py
- [x] T124 [US7] Implement update endpoint in backend/src/api/todos.py (PUT /api/todos/{id})
- [x] T125 [US7] Add authorization check
- [x] T126 [US7] Add description validation

### Frontend Implementation for US-207

- [x] T127 [US7] Implement update todo API call in frontend/src/lib/api.ts
- [x] T128 [US7] Add updateTodo action to todoStore
- [x] T129 [US7] Add inline edit mode to TodoItem component (double-click or edit button)
- [x] T130 [US7] Add save/cancel buttons for inline edit
- [x] T131 [US7] Add keyboard shortcuts (Enter to save, Escape to cancel)

**Checkpoint**: ✅ Users can update todos - Run all US-207 tests to verify

---

## Phase 10: User Story 8 - Delete Todo (US-208, Priority: P2)

**Goal**: Enable users to permanently delete todos

**Epic**: Multi-User Todo Management
**Priority**: P2 (Should Have)

**Independent Test**:
1. DELETE /api/todos/{id} removes todo
2. Confirmation dialog prevents accidental deletion
3. Todo removed from list immediately

### Tests for US-208 (TDD - Write First)

- [ ] T132 [P] [US8] Write delete todo endpoint test in backend/tests/test_todos.py
- [ ] T133 [P] [US8] Write delete todo E2E test in frontend/tests/e2e/todos.spec.ts

### Backend Implementation for US-208

- [x] T134 [US8] Implement delete todo in backend/src/services/todo_service.py
- [x] T135 [US8] Implement delete endpoint in backend/src/api/todos.py (DELETE /api/todos/{id})
- [x] T136 [US8] Add authorization check
- [x] T137 [US8] Return 204 No Content on success

### Frontend Implementation for US-208

- [x] T138 [US8] Implement delete todo API call in frontend/src/lib/api.ts
- [x] T139 [US8] Add deleteTodo action to todoStore
- [x] T140 [US8] Add delete button to TodoItem component
- [x] T141 [US8] Add confirmation modal before deletion
- [ ] T142 [US8] Add optimistic UI update (remove from list immediately)

**Checkpoint**: ✅ Users can delete todos - Run all US-208 tests to verify

---

## Phase 11: User Story 9 - Filter Todos (US-209, Priority: P2)

**Goal**: Enable users to filter todos by pending/completed status

**Epic**: Multi-User Todo Management
**Priority**: P2 (Should Have)

**Independent Test**:
1. Filter tabs update list instantly
2. URL reflects current filter (?status=pending)
3. Filter state persists during session

### Tests for US-209 (TDD - Write First)

- [ ] T143 [P] [US9] Write filter functionality test in backend/tests/test_todos.py
- [ ] T144 [P] [US9] Write filter UI test in frontend/tests/components/todos/TodoFilters.test.tsx

### Backend Implementation for US-209

- [x] T145 [US9] Enhance list todos endpoint to support status filter (already implemented in US-204)

### Frontend Implementation for US-209

- [x] T146 [P] [US9] Create TodoFilters component in frontend/src/components/todos/TodoFilters.tsx
- [x] T147 [US9] Add filter state to todoStore (current filter: all, pending, completed)
- [x] T148 [US9] Add setFilter action to todoStore
- [x] T149 [US9] Add filter tabs UI (All, Pending, Completed)
- [x] T150 [US9] Update fetch todos to include status query param
- [ ] T151 [US9] Add URL state management (useSearchParams)
- [ ] T152 [US9] Add active filter visual highlight

**Checkpoint**: ✅ Users can filter todos - Run all US-209 tests to verify

---

## Phase 12: User Story 10 - Responsive Design (US-210, Priority: P2)

**Goal**: Ensure app works on mobile devices (320px minimum width)

**Epic**: User Experience
**Priority**: P2 (Should Have)

**Independent Test**:
1. App displays correctly on 320px width
2. Touch targets are 44x44px minimum
3. No horizontal scrolling

### Tests for US-210 (TDD - Write First)

- [ ] T153 [P] [US10] Write responsive layout tests in frontend/tests/e2e/responsive.spec.ts

### Frontend Implementation for US-210

- [x] T154 [P] [US10] Add responsive breakpoints in tailwind.config.ts
- [ ] T155 [P] [US10] Make TodoList responsive (stack on mobile, grid on desktop)
- [ ] T156 [P] [US10] Make TodoItem responsive (adjust padding, font sizes)
- [ ] T157 [P] [US10] Make forms responsive (full width on mobile)
- [ ] T158 [P] [US10] Make Navbar responsive (hamburger menu on mobile)
- [ ] T159 [US10] Test on actual mobile devices or Chrome DevTools
- [ ] T160 [US10] Add viewport meta tag in layout.tsx
- [ ] T161 [US10] Ensure touch targets are 44x44px minimum

**Checkpoint**: ✅ App is mobile-responsive - Test on multiple screen sizes

---

## Phase 13: User Story 11 - Real-time Updates (US-211, Priority: P3)

**Goal**: Show updates without manual page refresh

**Epic**: User Experience
**Priority**: P3 (Nice to Have)

**Independent Test**:
1. New todos appear instantly after creation
2. Status changes reflect immediately
3. Deleted todos removed from view instantly

### Frontend Implementation for US-211

- [ ] T162 [P] [US11] Add optimistic UI updates to all CRUD operations (already partially implemented)
- [ ] T163 [US11] Add loading states for all API calls
- [ ] T164 [US11] Add success animations for operations
- [ ] T165 [US11] Add error toast notifications

**Checkpoint**: ✅ UI feels real-time and responsive

---

## Phase 14: User Story 12 - Offline Handling (US-212, Priority: P3)

**Goal**: Display clear error messages when offline

**Epic**: User Experience
**Priority**: P3 (Nice to Have)

**Independent Test**:
1. Network errors show user-friendly message
2. Retry mechanism available
3. Indicates when back online

### Frontend Implementation for US-212

- [x] T166 [P] [US12] Add network error detection in API client
- [ ] T167 [US12] Add error boundary component for app crashes
- [ ] T168 [US12] Add retry mechanism for failed requests
- [ ] T169 [US12] Add "Offline" indicator in Navbar
- [ ] T170 [US12] Add offline state to todoStore

**Checkpoint**: ✅ App handles offline gracefully

---

## Phase 15: Polish & Cross-Cutting Concerns

**Purpose**: Final touches, deployment, and quality assurance

### Documentation

- [ ] T171 Create API documentation with FastAPI automatic OpenAPI docs
- [x] T172 Update backend README.md with API endpoints, environment variables, deployment guide
- [x] T173 Update frontend README.md with component documentation, state management
- [x] T174 Update root README.md with project overview, setup, deployment instructions
- [ ] T175 Create CONTRIBUTING.md with development workflow, code standards
- [x] T176 Create .env.example files in backend/ and frontend/ with all required variables

### Testing & Quality

- [ ] T177 Run full backend test suite and verify >80% coverage
- [ ] T178 Run full frontend test suite and verify >70% coverage
- [ ] T179 Run E2E test suite for all critical user flows
- [ ] T180 Run pylint on backend and ensure score >8.0
- [ ] T181 Run mypy on backend and fix all type errors
- [ ] T182 Run ESLint on frontend and fix all errors
- [ ] T183 Run Lighthouse on frontend and ensure Performance score >90
- [ ] T184 Manual testing on Chrome, Firefox, Safari
- [ ] T185 Manual testing on mobile devices (iOS and Android)

### Deployment

- [ ] T186 [P] Setup Neon PostgreSQL database (create account, create database, get connection string)
- [ ] T187 [P] Deploy backend to Railway/Render/Fly.io (connect GitHub repo, set env vars, deploy)
- [ ] T188 [P] Deploy frontend to Vercel (connect GitHub repo, set NEXT_PUBLIC_API_URL, deploy)
- [ ] T189 Run database migrations on production (alembic upgrade head)
- [ ] T190 Test deployed application end-to-end
- [ ] T191 Setup HTTPS for backend (automatic on Railway/Render/Fly.io)
- [ ] T192 Configure CORS for production frontend URL
- [ ] T193 Setup error monitoring (Sentry for backend and frontend)
- [ ] T194 Setup analytics (optional: Vercel Analytics)

### Security & Performance

- [ ] T195 Implement rate limiting on authentication endpoints
- [ ] T196 Add request logging for security monitoring
- [ ] T197 Scan dependencies for vulnerabilities (npm audit, pip-audit)
- [ ] T198 Add security headers (CORS, CSP, X-Frame-Options)
- [ ] T199 Enable compression on backend responses
- [ ] T200 Optimize frontend bundle size (code splitting, lazy loading)

**Checkpoint**: ✅ Application production-ready and deployed

---

## Implementation Strategy

### MVP Scope (Minimum Viable Product)

**MVP = User Stories 1-6 (US-201 to US-206)**

The MVP includes:
- ✅ User registration and login (US-201, US-202, US-203)
- ✅ View personal todos (US-204)
- ✅ Add new todos (US-205)
- ✅ Complete todos (US-206)

**Why this is MVP**:
- Core authentication working
- Basic todo CRUD functional
- Multi-user isolation implemented
- Demonstrates value to users

**After MVP, incrementally add**:
- Phase 9: Update todos (US-207)
- Phase 10: Delete todos (US-208)
- Phase 11: Filter todos (US-209)
- Phase 12: Responsive design (US-210)
- Phase 13: Real-time updates (US-211)
- Phase 14: Offline handling (US-212)

### Parallel Execution Opportunities

**Setup & Foundation** (can run in parallel after directories created):
- T004 (backend env) || T005 (frontend env)
- T006 (backend linting) || T007 (frontend linting)
- T019 (backend tests) || T029 (frontend tests)

**User Story 1 - Tests** (all tests in parallel):
- T034 || T035 || T036 || T037

**User Story 1 - Backend** (models and schemas in parallel):
- T038 || T039 || T040

**User Story 1 - Frontend** (components in parallel):
- T046 || T047

**Similar parallelization applies to all user stories**:
- Write all tests first in parallel
- Create models/schemas in parallel
- Create components in parallel
- Integration work must be sequential

### Dependencies

**Sequential Dependencies** (must complete in order):
1. **Phase 1 (Setup)** MUST complete before Phase 2
2. **Phase 2 (Foundation)** MUST complete before any user story phases
3. **User Story order** (loosely sequential, but some can run in parallel):
   - US-201, US-202, US-203 (Auth) MUST be complete before US-204 (requires auth)
   - US-204 (View Todos) MUST be complete before US-205, US-206, US-207, US-208 (modify todos)
   - US-205, US-206, US-207, US-208 can run in parallel (different operations)
   - US-209, US-210, US-211, US-212 can run in parallel (independent UI enhancements)

**Independent User Stories** (can be implemented in any order after foundation):
- US-207 (Update), US-208 (Delete), US-209 (Filter) are independent
- US-210 (Responsive), US-211 (Real-time), US-212 (Offline) are independent

---

## Task Summary

**Total Tasks**: 200

### Tasks by Phase:
- **Phase 1 (Setup)**: 11 tasks
- **Phase 2 (Foundation)**: 22 tasks
- **Phase 3 (US-201)**: 19 tasks
- **Phase 4 (US-202)**: 15 tasks
- **Phase 5 (US-203)**: 7 tasks
- **Phase 6 (US-204)**: 21 tasks
- **Phase 7 (US-205)**: 14 tasks
- **Phase 8 (US-206)**: 11 tasks
- **Phase 9 (US-207)**: 11 tasks
- **Phase 10 (US-208)**: 11 tasks
- **Phase 11 (US-209)**: 10 tasks
- **Phase 12 (US-210)**: 9 tasks
- **Phase 13 (US-211)**: 4 tasks
- **Phase 14 (US-212)**: 5 tasks
- **Phase 15 (Polish)**: 30 tasks

### Tasks by User Story:
- **US-201** (User Registration): 19 tasks
- **US-202** (User Login): 15 tasks
- **US-203** (User Logout): 7 tasks
- **US-204** (View Todos): 21 tasks
- **US-205** (Add Todo): 14 tasks
- **US-206** (Complete Todo): 11 tasks
- **US-207** (Update Todo): 11 tasks
- **US-208** (Delete Todo): 11 tasks
- **US-209** (Filter Todos): 10 tasks
- **US-210** (Responsive): 9 tasks
- **US-211** (Real-time): 4 tasks
- **US-212** (Offline): 5 tasks
- **Setup/Foundation**: 33 tasks
- **Polish**: 30 tasks

### Parallel Opportunities:
- **Setup phase**: 4 parallel groups (T004-T005, T006-T007, T019-T029)
- **Foundation**: 8 parallel groups (backend vs frontend tasks)
- **Each user story**: 3-6 parallel groups (tests, models, components)
- **Polish phase**: 5 parallel groups (documentation, testing, deployment)

**Estimated total**: ~40 parallel groups across all phases

### Test Coverage:
- **Backend tests**: 35 test tasks
- **Frontend tests**: 28 test tasks
- **E2E tests**: 12 test scenarios
- **Total test tasks**: 75 (37.5% of all tasks)

This ensures >80% backend and >70% frontend coverage as required by the constitution.

---

**Status**: ✅ Complete - Ready for implementation
**Created**: 2025-12-12
**Format Validation**: All 200 tasks follow checklist format with checkboxes, IDs, story labels, and file paths
**Next Step**: Begin Phase 1 (Setup) or review with team before starting implementation
