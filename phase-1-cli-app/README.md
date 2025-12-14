# Phase I: CLI Todo Application

> A simple, robust command-line todo application built with Python

**Part of**: Evolution of Todo Hackathon Project
**Phase**: I - CLI Application
**Status**: ✅ Completed

---

## Overview

This is Phase I of the Evolution of Todo project, which will progress through five phases from a simple CLI to a cloud-native distributed system. This phase establishes the foundational data model and business logic that will be extended in later phases.

**What This Phase Delivers**:
- ✅ Command-line todo application with CRUD operations
- ✅ Persistent local storage (JSON or SQLite)
- ✅ Comprehensive test coverage (>80%)
- ✅ Clean, maintainable Python code
- ✅ Foundation for Phase II web application

---

## Features

- **Add Todos**: Quickly create new tasks from the command line
- **List Todos**: View all tasks or filter by status (pending/completed)
- **Complete Todos**: Mark tasks as done with a single command
- **Update Todos**: Edit task descriptions as needs change
- **Delete Todos**: Remove tasks that are no longer relevant
- **Persistent Storage**: All data saved automatically, survives restarts
- **Error Handling**: Clear, helpful error messages for all edge cases

---

## Installation

### Prerequisites

- Python 3.11 or higher
- pip (Python package installer)

### Install from Source

```bash
# Clone the repository
cd phase-1-cli-app

# Install dependencies
pip install -r requirements.txt

# Install in development mode
pip install -e .
```

---

## Quick Start

### Basic Usage

```bash
# Add a new todo
todo add "Buy groceries"

# List all todos
todo list

# Mark todo as complete
todo complete 1

# Update a todo
todo update 1 "Buy organic groceries"

# Delete a todo
todo delete 1

# Get help
todo --help
```

### Filtering by Status

```bash
# Show only pending todos
todo list --status pending

# Show only completed todos
todo list --status completed
```

---

## Commands Reference

| Command | Description | Example |
| ------- | ----------- | ------- |
| `todo add <description>` | Create a new todo | `todo add "Finish report"` |
| `todo list` | Show all todos | `todo list` |
| `todo list --status <status>` | Filter by pending/completed | `todo list --status pending` |
| `todo complete <id>` | Mark todo as done | `todo complete 3` |
| `todo update <id> <description>` | Change todo text | `todo update 3 "Updated task"` |
| `todo delete <id>` | Remove a todo | `todo delete 3` |
| `todo help` | Show help information | `todo help` |

---

## Architecture

### Project Structure

```
phase-1-cli-app/
├── src/                    # Source code
│   ├── __init__.py
│   ├── cli.py             # CLI command definitions
│   ├── models.py          # Todo and TodoStore classes
│   ├── storage.py         # File I/O operations
│   └── utils.py           # Helper functions
├── tests/                  # Test suite
│   ├── __init__.py
│   ├── test_cli.py        # CLI command tests
│   ├── test_models.py     # Model logic tests
│   └── test_storage.py    # Storage layer tests
├── data/                   # Data storage (created at runtime)
│   └── todos.json         # Todo data file
├── specs.md               # Phase I specifications
├── task.md                # Implementation task breakdown
├── plan.md                # Implementation plan
├── implementation.md      # Implementation log
├── README.md              # This file
├── requirements.txt       # Python dependencies
└── pyproject.toml         # Project configuration
```

### Data Model

```python
Todo:
  - id: int (unique, auto-increment)
  - description: str (1-500 characters)
  - status: "pending" | "completed"
  - created_at: datetime
  - completed_at: datetime | None
```

---

## Development

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src --cov-report=html

# Run specific test file
pytest tests/test_models.py -v
```

### Code Quality

```bash
# Format code
black src/ tests/

# Lint code
pylint src/
# or
ruff check src/

# Type check
mypy src/
```

### Test-Driven Development

This project follows TDD methodology:
1. Write tests first (Red)
2. Implement to pass tests (Green)
3. Refactor for quality

See `task.md` for detailed TDD workflow.

---

## Data Storage

### Location

Todos are stored in `data/todos.json` (or `data/todos.db` if using SQLite).

### Backup

To backup your todos:

```bash
# JSON storage
cp data/todos.json data/todos.backup.json

# SQLite storage
cp data/todos.db data/todos.backup.db
```

### Data Format (JSON)

```json
{
  "next_id": 4,
  "todos": [
    {
      "id": 1,
      "description": "Buy groceries",
      "status": "pending",
      "created_at": "2025-12-12T10:30:00",
      "completed_at": null
    },
    {
      "id": 2,
      "description": "Finish report",
      "status": "completed",
      "created_at": "2025-12-12T09:15:00",
      "completed_at": "2025-12-12T14:45:00"
    }
  ]
}
```

---

## Troubleshooting

### "Command 'todo' not found"

**Solution**: Install the package in development mode:
```bash
pip install -e .
```

### "Data file is corrupted"

**Solution**: The app will automatically create a backup and initialize a new file. Your corrupted data is saved as `data/todos.json.backup`.

### "Permission denied" when saving

**Solution**: Check that you have write permissions in the `data/` directory:
```bash
chmod 755 data/
```

### "No todos found" but I added some

**Solution**: Check that you're running the app from the correct directory, or that the data file exists:
```bash
ls -la data/todos.json
```

---

## Contributing

### Development Workflow

1. **Branch**: Create feature branch from `master`
2. **Tests**: Write tests first (TDD)
3. **Implement**: Code to pass tests
4. **Quality**: Run Black, Pylint, mypy
5. **Test**: Ensure >80% coverage
6. **Document**: Update README if needed
7. **Commit**: Use conventional commits format

### Code Standards

- Follow PEP 8 conventions
- Add type hints to all functions
- Write docstrings for public APIs
- Maintain >80% test coverage
- Keep cyclomatic complexity <10

---

## Roadmap

### Phase I (Current)
- ✅ CLI application with CRUD operations
- ✅ Persistent local storage
- ✅ Comprehensive test coverage

### Phase II (Next)
- 🔄 Web application with Next.js frontend
- 🔄 PostgreSQL database
- 🔄 User authentication
- 🔄 Multi-user support

### Future Phases
- **Phase III**: AI chatbot integration
- **Phase IV**: Kubernetes deployment
- **Phase V**: Cloud-native architecture

---

## Documentation

- **specs.md**: Complete Phase I specifications
- **task.md**: Implementation task breakdown
- **plan.md**: Detailed implementation plan
- **implementation.md**: Development log and decisions

---

## License

Part of the Evolution of Todo Hackathon Project

---

## Questions or Issues?

See troubleshooting section above or consult the project documentation in:
- `specs.md` - Requirements and success criteria
- `task.md` - Task details and acceptance criteria
- Project Constitution - `.specify/memory/constitution.md`

---

**Version**: 1.0.0
**Last Updated**: 2025-12-12
**Status**: ✅ Complete - Production Ready
