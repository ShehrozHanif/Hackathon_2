---
id: 001
title: Create Todo App Constitution
stage: constitution
date: 2026-02-17
surface: agent
model: claude-opus-4-6
feature: none
branch: master
user: Shehroz Hanif
command: /sp.constitution
labels: ["constitution", "todo-app", "project-setup"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
  - AGENTS.md
tests:
  - N/A
---

## Prompt

Project: Todo In-Memory Python Console App — A CLI app managing tasks in temporary memory using Python 3.13+ and UV.

Core principles:
- Spec-Driven Development: No manual code. All code generated from validated specs via Claude Code.
- Test-First (TDD): Tests written before implementation. Red-Green-Refactor enforced.
- In-Memory Only: All data stored in Python data structures (list/dict). No database, no file I/O, no persistence.
- Simplicity: Standard library only. No third-party packages. YAGNI principle.
- CLI Interface: Text-based input/output via console. Clear menus, user-friendly prompts.

Key standards:
- Python 3.13+ with type hints on all functions
- snake_case for functions/variables, PascalCase for classes
- Google-style docstrings on all public functions
- Each feature must have unit tests with minimum 80% coverage
- All tasks must have unique integer IDs (auto-incremented)
- Task model: id, title, description, completed (boolean)
- Input validation: reject empty titles, handle invalid IDs gracefully
- Error messages must be clear and user-friendly

Constraints:
- No third-party libraries (stdlib only)
- No file I/O or database — pure in-memory storage
- No manual code writing — all code via Claude Code
- Python 3.13+ and UV package manager
- Console-based interface only (no GUI, no web)

Success criteria:
- All 5 features working: Add, View, Update, Delete, Mark Complete
- All features have unit tests
- Clean separation of concerns (data layer, business logic, UI)
- Code traces back to spec tasks
- App runs with `uv run python src/main.py`

## Response snapshot

Created constitution v1.0.0 at `.specify/memory/constitution.md` with 6 core principles:
1. Spec-Driven Development (NON-NEGOTIABLE) — all code from validated specs
2. Test-First (NON-NEGOTIABLE) — TDD with Red-Green-Refactor
3. In-Memory Only (NON-NEGOTIABLE) — no persistence, Python data structures only
4. Simplicity — stdlib only, YAGNI, no over-engineering
5. CLI Interface — text-based console with clear menus and status indicators
6. Clean Architecture — separation into data/business/presentation layers

Also defined: Technical Constraints, Quality Gates (7 gates), and Governance section.
Templates verified compatible: plan-template.md, spec-template.md, tasks-template.md.

## Outcome

- Impact: Constitution established as project foundation; all downstream artifacts (spec, plan, tasks) will inherit these constraints
- Tests: N/A (constitution phase)
- Files: .specify/memory/constitution.md (created), AGENTS.md (created)
- Next prompts: /sp.specify to define the 5 todo features, then git commit constitution
- Reflection: Constitution covers all hackathon requirements; 6 principles map cleanly to project needs

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Proceed to /sp.specify for feature definition
