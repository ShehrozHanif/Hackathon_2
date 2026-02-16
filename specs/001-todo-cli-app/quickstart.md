# Quickstart: Todo In-Memory Python Console App

## Prerequisites

- Python 3.13+
- UV package manager installed

## Setup

```bash
# Clone the repository
git clone <repo-url>
cd phase_1

# Initialize UV (if not already done)
uv init

# Install dev dependencies (pytest, pytest-cov)
uv add --dev pytest pytest-cov
```

## Run the Application

```bash
uv run python src/main.py
```

The app displays a numbered menu:
```
=== Todo App ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Complete
6. Exit
Choose an option:
```

## Run Tests

```bash
# Run all tests
uv run pytest

# Run tests with coverage report
uv run pytest --cov=src --cov-report=term-missing

# Run a specific test file
uv run pytest tests/test_task_model.py
```

## Project Structure

```
src/
├── main.py              # Entry point
├── models/task.py       # Task dataclass + TaskStore
├── services/task_service.py  # Business logic + validation
└── cli/handlers.py      # Menu and user interaction

tests/
├── test_task_model.py   # Task creation tests
├── test_task_store.py   # Storage operation tests
├── test_task_service.py # Business logic tests
└── test_cli_handlers.py # CLI interaction tests
```

## Key Constraints

- **In-memory only**: All data is lost when the app exits
- **Standard library only**: No third-party runtime packages
- **TDD**: All tests written before implementation code
