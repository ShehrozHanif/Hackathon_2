# Research: Todo In-Memory Python Console App

**Feature**: 001-todo-cli-app
**Date**: 2026-02-17
**Status**: Complete — No NEEDS CLARIFICATION items found

## Summary

This feature has no unresolved technical unknowns. The technology stack (Python 3.13+, stdlib, pytest) is well-established and the requirements are clear from the spec. This document records the research decisions for traceability.

## Research Items

### R-001: Data Structure for Task Storage

**Decision**: Use `dataclasses.dataclass` for Task and a plain Python `list[Task]` for storage within a `TaskStore` class.

**Rationale**: Dataclasses provide type-safe field definitions, default values, automatic `__init__`, `__repr__`, and `__eq__` — all from stdlib. A list provides ordered insertion and simple iteration. No need for dict-based lookup since the task count will be small (single-user CLI app).

**Alternatives considered**:
- `dict[int, Task]` — O(1) lookup by ID, but over-engineering for a small dataset. List linear scan is sufficient.
- `NamedTuple` — Immutable, which would require creating new instances on every update. Dataclass is mutable and simpler.
- Plain `dict` (no dataclass) — Loses type safety and structure. Not recommended.

### R-002: ID Generation Strategy

**Decision**: Use a monotonically increasing integer counter (`_next_id`) in `TaskStore`. Increment on every `add()` call. Never decrement on delete.

**Rationale**: Constitution requires unique IDs that are never reused after deletion (FR-004, FR-005). A simple counter achieves this with zero complexity.

**Alternatives considered**:
- UUID — Over-engineering for a CLI app; harder for users to type.
- Reuse deleted IDs — Explicitly forbidden by FR-005.

### R-003: Testing CLI Input/Output

**Decision**: Use pytest's `monkeypatch` fixture to mock `builtins.input` and `capsys` to capture stdout for output assertions.

**Rationale**: The CLI layer uses `input()` and `print()` directly. Monkeypatching is the standard pytest approach for testing interactive console apps without introducing third-party mocks.

**Alternatives considered**:
- `unittest.mock.patch` — Works but monkeypatch is more idiomatic in pytest.
- Abstracting I/O behind an interface — Over-engineering for this scope; violates Simplicity principle.

### R-004: Error Handling Pattern

**Decision**: Business logic (TaskService) raises `ValueError` for validation errors and returns `None` for not-found cases. Presentation layer (CLIHandler) catches exceptions and translates to user-friendly messages.

**Rationale**: Clean separation of concerns. Services define what's invalid; CLI decides how to communicate it. No unhandled exceptions reach the user.

**Alternatives considered**:
- Custom exception hierarchy — Over-engineering for 2 error types (validation + not-found).
- Return error codes — Less Pythonic; harder to read.

### R-005: pytest-cov as Dev Dependency

**Decision**: Use `pytest-cov` as the only non-stdlib dev dependency for coverage reporting. It is a testing tool, not a runtime dependency, so it does not violate the "standard library only" constitution principle.

**Rationale**: Constitution requires minimum 80% coverage (Quality Gate 2). pytest-cov integrates with pytest to measure and report coverage. The constitution's "no third-party packages" constraint applies to application runtime, not dev/test tooling.

**Alternatives considered**:
- `coverage.py` standalone — Works but requires separate invocation; pytest-cov is more convenient.
- No coverage tool — Cannot verify the 80% quality gate.
