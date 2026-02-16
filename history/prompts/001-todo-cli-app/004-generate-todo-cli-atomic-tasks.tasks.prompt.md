---
id: 004
title: Generate Todo CLI Atomic Tasks
stage: tasks
date: 2026-02-17
surface: agent
model: claude-opus-4-6
feature: 001-todo-cli-app
branch: 001-todo-cli-app
user: Shehroz Hanif
command: /sp.tasks
labels: ["tasks", "todo-app", "tdd", "atomic-tasks", "user-stories"]
links:
  spec: specs/001-todo-cli-app/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/001-todo-cli-app/tasks.md
tests:
  - N/A
---

## Prompt

Todo In-Memory Python Console App — Generate atomic TDD tasks for the 5-feature CLI todo app based on plan.md architecture (models/services/cli layers)

## Response snapshot

Generated `specs/001-todo-cli-app/tasks.md` with 37 atomic tasks across 9 phases:

- Phase 1: Setup (4 tasks) — project structure, UV init, __init__.py files, pyproject.toml
- Phase 2: Foundational (5 tasks) — Task dataclass + TaskStore with TDD (RED then GREEN)
- Phase 3: US6 Main Menu (4 tasks) — CLIHandler menu loop, exit, invalid input handling
- Phase 4: US1 Add Task (4 tasks) — add_task service + handle_add CLI with TDD
- Phase 5: US2 View Tasks (4 tasks) — get_all service + handle_view CLI with TDD
- Phase 6: US3 Mark Complete (4 tasks) — toggle_complete service + handle_mark_complete CLI with TDD
- Phase 7: US4 Update Task (4 tasks) — update_task service + handle_update CLI with TDD
- Phase 8: US5 Delete Task (4 tasks) — delete_task service + handle_delete CLI with TDD
- Phase 9: Polish (4 tasks) — main.py entry point, coverage check, integration test, docstrings

All tasks follow strict checklist format with [TaskID], [P] markers, [Story] labels, and file paths.
FR traceability table maps all 37 tasks to FR-001 through FR-019.
TDD RED-GREEN cycle enforced in every feature phase.

## Outcome

- Impact: Complete task list generated; 37 atomic tasks ready for /sp.implement execution
- Tests: N/A (tasks phase — tests defined within tasks for TDD)
- Files: specs/001-todo-cli-app/tasks.md (created)
- Next prompts: /sp.analyze for cross-artifact consistency check, then /sp.implement to execute tasks
- Reflection: Tasks cleanly map to user stories and FR requirements; TDD cycle explicit in every phase; parallel opportunities identified for test writing

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): Format validation PASS (all 37 tasks have checkbox + ID + file path)
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Proceed to /sp.analyze then /sp.implement
