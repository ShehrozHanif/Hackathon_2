<!--
  Sync Impact Report
  ==================
  Version change: 0.0.0 → 1.0.0 (MAJOR — initial ratification)
  Modified principles: N/A (initial creation)
  Added sections:
    - Core Principles (6 principles)
    - Technical Constraints
    - Quality Gates
    - Governance
  Removed sections: N/A
  Templates requiring updates:
    - .specify/templates/plan-template.md — ✅ compatible (Constitution Check section exists)
    - .specify/templates/spec-template.md — ✅ compatible (User Scenarios + Requirements sections exist)
    - .specify/templates/tasks-template.md — ✅ compatible (test-first pattern, phase structure align)
  Follow-up TODOs: None
-->

# Todo In-Memory Python Console App Constitution

## Core Principles

### I. Spec-Driven Development (NON-NEGOTIABLE)

All code MUST be generated through Claude Code based on validated specifications.
No manual code writing is permitted at any stage.

- Every piece of code MUST trace back to a validated task in spec files
- The lifecycle MUST follow: Specify → Plan → Tasks → Implement
- No task = No code. Unspecified work MUST NOT exist in the codebase
- Judges will review prompts, process, and iterations to verify compliance
- All specification iterations MUST be preserved in the `specs/` history folder

### II. Test-First (NON-NEGOTIABLE)

TDD is mandatory. Tests MUST be written before implementation code.

- Red-Green-Refactor cycle strictly enforced:
  1. RED: Write a failing test that defines expected behavior
  2. GREEN: Write the minimum code to make the test pass
  3. REFACTOR: Clean up while keeping all tests passing
- Minimum 80% test coverage across all modules
- Each of the 5 core features MUST have dedicated unit tests
- Tests MUST validate both success paths and error paths
- Testing framework: `pytest` (via `uv run pytest`)

### III. In-Memory Only (NON-NEGOTIABLE)

All data MUST be stored in Python data structures. No persistence.

- Storage MUST use Python built-in types: `list`, `dict`, or `dataclass`
- No file I/O for data storage (no JSON files, no CSV, no SQLite)
- No database connections of any kind
- Data is expected to be lost when the application exits
- This constraint simplifies the architecture and focuses on core logic

### IV. Simplicity

Start simple. Follow YAGNI (You Aren't Gonna Need It) principles.

- Standard library only — no third-party packages allowed
- No over-engineering: no ORMs, no dependency injection frameworks, no design pattern overkill
- Prefer flat structures over deep nesting
- Each module MUST have a single, clear responsibility
- If a simpler alternative exists, it MUST be chosen over a complex one
- Complexity MUST be justified in the plan if it exceeds minimal approach

### V. CLI Interface

The application MUST be a text-based console program with clear user interaction.

- Main menu MUST display all available operations with numbered options
- User input MUST be collected via `input()` prompts
- Output MUST be formatted for readability with clear status indicators:
  - `[X]` for completed tasks, `[ ]` for incomplete tasks
- Error messages MUST be user-friendly and actionable (not raw tracebacks)
- The app MUST run via `uv run python src/main.py`
- The app MUST loop until the user explicitly chooses to exit

### VI. Clean Architecture

Code MUST maintain separation of concerns across distinct layers.

- **Data Layer** (`src/models/`): Task data structure and in-memory storage
- **Business Logic** (`src/services/`): CRUD operations, validation, status toggling
- **Presentation** (`src/cli/`): User interface, menus, input/output formatting
- Each layer MUST be independently testable
- Presentation layer MUST NOT contain business logic
- Business logic MUST NOT contain print statements or direct user interaction

## Technical Constraints

- **Language**: Python 3.13+ (features up to 3.13 are permitted)
- **Package Manager**: UV (all commands via `uv run`)
- **Dependencies**: Standard library only. Zero third-party packages
- **Platform**: Console/terminal application
- **Task Model**: Each task MUST have: `id` (int, auto-incremented), `title` (str, non-empty), `description` (str), `completed` (bool, default False)
- **Input Validation**:
  - Reject empty titles with clear error message
  - Handle invalid/non-existent IDs gracefully
  - Handle non-numeric input where numbers expected
- **ID Generation**: Auto-incrementing integer starting from 1. IDs MUST NOT be reused after deletion

## Quality Gates

All work MUST pass these gates before completion:

1. **Spec Compliance**: Every feature traces to a specification requirement
2. **Test Coverage**: Minimum 80% coverage; all 5 features have unit tests
3. **Constitution Compliance**: Code follows all 6 principles above
4. **Input Validation**: All user inputs validated; no unhandled exceptions
5. **Clean Separation**: No layer violations (UI logic in services, business logic in CLI)
6. **Runnable**: App starts and runs correctly via `uv run python src/main.py`
7. **All Tests Pass**: `uv run pytest` exits with zero failures

## Governance

- This constitution supersedes all other practices for this project
- All generated code MUST be verified against these principles at each checkpoint
- Amendments require: documentation of change, rationale, and version increment
- Constitution MUST be committed to git before any feature specification work begins
- The `AGENTS.md` file provides runtime project context; this constitution provides non-negotiable rules

**Version**: 1.0.0 | **Ratified**: 2026-02-17 | **Last Amended**: 2026-02-17
