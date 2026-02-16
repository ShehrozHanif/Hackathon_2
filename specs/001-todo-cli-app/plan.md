# Implementation Plan: Todo In-Memory Python Console App

**Branch**: `001-todo-cli-app` | **Date**: 2026-02-17 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-todo-cli-app/spec.md`

## Summary

Build a Python 3.13+ CLI todo application with 5 core features (Add, View, Update, Delete, Mark Complete) using in-memory storage. The architecture follows a three-layer pattern: data layer (models), business logic (services), and presentation (CLI). All data is stored in Python data structures with no persistence. TDD with pytest enforced throughout.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: Standard library only (dataclasses, typing). pytest for testing (dev dependency only).
**Storage**: In-memory Python data structures (dataclass for Task, list for storage, counter for ID generation)
**Testing**: pytest via `uv run pytest`, pytest-cov for coverage reporting
**Target Platform**: Console/terminal application (cross-platform: Windows, macOS, Linux)
**Project Type**: Single project
**Performance Goals**: N/A (interactive CLI, single-user, no performance-sensitive operations)
**Constraints**: No file I/O, no database, no third-party runtime packages, stdlib only for application code
**Scale/Scope**: Single-user, single-session, ~6 source files, ~6 test files

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| # | Principle | Status | Evidence |
|---|-----------|--------|----------|
| I | Spec-Driven Development | PASS | All code traces to FR-001 through FR-019 in spec.md |
| II | Test-First (TDD) | PASS | Plan mandates RED-GREEN-REFACTOR; pytest as testing framework |
| III | In-Memory Only | PASS | Storage uses Python dataclass + list; no file I/O or database |
| IV | Simplicity | PASS | stdlib only; flat module structure; no design pattern overkill |
| V | CLI Interface | PASS | Numbered menu via input(); status indicators [X]/[ ]; runs via `uv run python src/main.py` |
| VI | Clean Architecture | PASS | Three layers: models/ (data), services/ (logic), cli/ (presentation) |

**Gate 1 Result**: ALL PASS. Proceeding to Phase 0.

## Project Structure

### Documentation (this feature)

```text
specs/001-todo-cli-app/
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
└── tasks.md             # Phase 2 output (/sp.tasks command)
```

### Source Code (repository root)

```text
src/
├── __init__.py          # Package marker
├── main.py              # Entry point — instantiates layers, runs menu loop
├── models/
│   ├── __init__.py      # Exports Task, TaskStore
│   └── task.py          # Task dataclass + TaskStore (in-memory list + ID counter)
├── services/
│   ├── __init__.py      # Exports TaskService
│   └── task_service.py  # CRUD operations, validation, business rules
└── cli/
    ├── __init__.py      # Exports CLI handler
    └── handlers.py      # Menu display, input prompts, output formatting

tests/
├── __init__.py
├── test_task_model.py   # Task dataclass creation, defaults, field validation
├── test_task_store.py   # TaskStore add/get/delete/list, ID auto-increment, ID non-reuse
├── test_task_service.py # TaskService CRUD, validation (empty title, invalid ID, toggle)
└── test_cli_handlers.py # CLI handlers with monkeypatched input/output (capsys)
```

**Structure Decision**: Single project layout with three packages under `src/` matching the constitution's Clean Architecture principle (models → services → cli). Tests mirror source structure at the repository root in `tests/`.

## Architecture Design

### Layer Dependency Flow

```text
main.py
  └──> cli/handlers.py      (Presentation Layer)
         └──> services/task_service.py  (Business Logic Layer)
                └──> models/task.py     (Data Layer)
```

**Rule**: Dependencies flow downward only. The CLI layer depends on services; services depend on models. No reverse dependencies.

### Data Layer — `src/models/task.py`

**Task** (dataclass):
- `id: int` — assigned by TaskStore, auto-incremented
- `title: str` — non-empty after trimming whitespace
- `description: str` — defaults to empty string
- `completed: bool` — defaults to False

**TaskStore** (class):
- `_tasks: list[Task]` — ordered list of all active tasks
- `_next_id: int` — starts at 1, increments on every add (never decrements on delete)
- `add(task_data) -> Task` — assigns ID, appends to list, increments counter
- `get_by_id(id) -> Task | None` — linear scan by ID
- `get_all() -> list[Task]` — returns copy of task list
- `update(id, **fields) -> Task | None` — updates fields on matching task
- `delete(id) -> bool` — removes task from list, returns success
- No persistence. No file I/O. Pure Python data structures.

### Business Logic Layer — `src/services/task_service.py`

**TaskService** (class):
- Takes `TaskStore` as constructor parameter (dependency injection for testability)
- `add_task(title, description) -> Task` — validates title (non-empty after strip), delegates to store
- `get_all_tasks() -> list[Task]` — delegates to store
- `get_task(id) -> Task | None` — delegates to store
- `update_task(id, title, description) -> Task | None` — validates ID exists, applies non-empty updates only
- `delete_task(id) -> bool` — validates ID exists, delegates to store
- `toggle_complete(id) -> Task | None` — validates ID exists, flips completed flag
- Raises `ValueError` for validation failures (empty title)
- Returns `None` for not-found cases (caller decides error message)

### Presentation Layer — `src/cli/handlers.py`

**CLIHandler** (class):
- Takes `TaskService` as constructor parameter
- `run()` — main menu loop: display menu, read choice, dispatch to handler, repeat until exit
- `display_menu()` — prints numbered options (1-6)
- `handle_add()` — prompts for title/description, calls service, shows confirmation
- `handle_view()` — calls service, formats task list with [X]/[ ] indicators
- `handle_update()` — prompts for ID, shows current values, prompts for new values (empty = keep)
- `handle_delete()` — prompts for ID, shows task, asks y/n confirmation
- `handle_mark_complete()` — prompts for ID, toggles status, shows result
- All `input()` calls live here. All `print()` calls live here.
- Error handling: catches ValueError, displays friendly messages, returns to menu

### Entry Point — `src/main.py`

```python
# Wiring: TaskStore → TaskService → CLIHandler → run()
store = TaskStore()
service = TaskService(store)
cli = CLIHandler(service)
cli.run()
```

### Input Validation Strategy

| Input Type | Where Validated | How |
|------------|----------------|-----|
| Empty title | TaskService.add_task / update_task | `title.strip()` — if empty, raise ValueError |
| Non-numeric ID | CLIHandler (handle_*) | `int(input())` in try/except ValueError |
| Non-existent ID | TaskService (get/update/delete/toggle) | Returns None; CLI shows "not found" |
| Invalid menu choice | CLIHandler.run() | Check against valid range 1-6 |
| Delete confirmation | CLIHandler.handle_delete() | Check input against "y"/"n" (case-insensitive) |

### Testing Strategy

**Framework**: pytest via `uv run pytest`
**Coverage**: pytest-cov targeting minimum 80%

| Test File | Layer | What's Tested | Approach |
|-----------|-------|---------------|----------|
| test_task_model.py | Data | Task dataclass creation, defaults, field access | Direct instantiation |
| test_task_store.py | Data | Add, get, get_all, update, delete, ID auto-increment, ID non-reuse | Direct method calls |
| test_task_service.py | Business | CRUD operations, empty title rejection, invalid ID handling, toggle | Inject real TaskStore |
| test_cli_handlers.py | Presentation | Menu display, all 5 feature handlers, error messages | monkeypatch input(), capsys for output |

**TDD Cycle** (per task):
1. RED — Write failing test defining expected behavior
2. GREEN — Write minimum code to pass
3. REFACTOR — Clean up, ensure all tests still pass

## Constitution Re-Check (Post-Design)

| # | Principle | Status | Evidence |
|---|-----------|--------|----------|
| I | Spec-Driven Development | PASS | Every module maps to FR requirements; tasks.md will trace to spec |
| II | Test-First (TDD) | PASS | 4 test files cover all 3 layers; RED-GREEN-REFACTOR enforced |
| III | In-Memory Only | PASS | TaskStore uses list + int counter; no file/DB anywhere |
| IV | Simplicity | PASS | 6 source files, 4 test files; dataclass + classes only; no frameworks |
| V | CLI Interface | PASS | CLIHandler manages numbered menu, input(), print(), status indicators |
| VI | Clean Architecture | PASS | models/ → services/ → cli/ with one-way dependencies |

**Gate 2 Result**: ALL PASS. Plan ready for `/sp.tasks`.

## Complexity Tracking

> No violations detected. No complexity justifications needed.

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| None | — | — |
