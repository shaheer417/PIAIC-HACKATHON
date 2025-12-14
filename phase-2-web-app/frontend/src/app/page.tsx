/**
 * Phase 2 Todo App - Home Page
 * Minimal page for docker-compose testing
 */
export default function Home() {
  return (
    <main className="flex min-h-screen flex-col items-center justify-center p-24">
      <div className="text-center">
        <h1 className="text-4xl font-bold mb-4">Phase 2 Todo App</h1>
        <p className="text-xl text-gray-600">
          Full-stack todo application with authentication
        </p>
        <div className="mt-8">
          <p className="text-sm text-gray-500">Frontend: Next.js + TypeScript + Tailwind CSS</p>
          <p className="text-sm text-gray-500">Backend: FastAPI + PostgreSQL</p>
        </div>
      </div>
    </main>
  );
}
