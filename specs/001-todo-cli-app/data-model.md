# Data Model: Todo In-Memory Python Console App

**Feature**: 001-todo-cli-app
**Date**: 2026-02-17
**Source**: spec.md (Key Entities) + plan.md (Architecture Design)

## Entities

### Task

The only data entity in the system. Represents a single to-do item.

| Field | Type | Required | Default | Validation |
|-------|------|----------|---------|------------|
| id | int | Yes (auto-assigned) | Auto-incremented from 1 | Positive integer, unique, never reused |
| title | str | Yes | — | Non-empty after stripping whitespace |
| description | str | No | "" (empty string) | Any string accepted |
| completed | bool | No | False | Boolean only |

**Behavior**:
- `id` is assigned by `TaskStore.add()`, not by the caller
- `title` is validated at the service layer before storage
- `completed` toggles between True/False via `TaskService.toggle_complete()`
- Tasks are stored in insertion order

### State Transitions

```text
[Created] ──add()──> [Incomplete] ──toggle()──> [Complete]
                          ^                          │
                          └──────toggle()────────────┘

[Any State] ──delete()──> [Removed] (ID permanently retired)
```

## Storage Design

### TaskStore

In-memory storage container. No persistence.

| Attribute | Type | Purpose |
|-----------|------|---------|
| _tasks | list[Task] | Ordered collection of active tasks |
| _next_id | int | Counter starting at 1; increments on add; never decrements |

**Invariants**:
- `_next_id` is always greater than any existing or previously existing task ID
- `_tasks` contains only active (non-deleted) tasks
- Task IDs within `_tasks` are unique
- Insertion order is preserved

## Relationships

No relationships. Task is the only entity. No foreign keys, no joins, no references.

## Traceability

| Data Model Element | Spec Requirement |
|-------------------|-----------------|
| Task.id (auto-increment) | FR-004 |
| Task.id (never reused) | FR-005 |
| Task.title (non-empty) | FR-003, FR-015 |
| Task.description (optional) | FR-003 |
| Task.completed (default False) | FR-006 |
| TaskStore (in-memory list) | FR-018 |
| Status indicators [X]/[ ] | FR-007 |
