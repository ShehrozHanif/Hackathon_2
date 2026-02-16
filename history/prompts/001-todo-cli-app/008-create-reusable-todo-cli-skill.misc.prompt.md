---
id: 008
title: Create Reusable Todo CLI Skill
stage: misc
date: 2026-02-17
surface: agent
model: claude-opus-4-6
feature: 001-todo-cli-app
branch: 001-todo-cli-app
user: Shehroz Hanif
command: custom
labels: ["skill", "reusable-intelligence", "todo-app", "claude-code"]
links:
  spec: specs/001-todo-cli-app/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - .claude/skills/todo-cli-generator/SKILL.md
  - .claude/skills/todo-cli-generator/templates/data-layer.md
  - .claude/skills/todo-cli-generator/templates/service-layer.md
  - .claude/skills/todo-cli-generator/templates/cli-layer.md
  - .claude/skills/todo-cli-generator/templates/pyproject.toml.md
  - .claude/skills/todo-cli-generator/examples/test-patterns.md
tests:
  - N/A (skill creation, no tests)
---

## Prompt

read @how_to_create_skill.md and use the concept of re-useable intelligence and make a skill of this todo_cli project so later when i apply this skill so it take less time and create a todo_cli same like this because of re-useable intelligence concept using skill

## Response snapshot

Created a complete reusable skill at `.claude/skills/todo-cli-generator/` with 6 files:

- **SKILL.md** — Main entrypoint with architecture overview, 5-phase implementation steps, key design decisions table, critical invariants, and test strategy summary
- **templates/data-layer.md** — Task dataclass + TaskStore with exact code and invariants
- **templates/service-layer.md** — TaskService with validation rules table
- **templates/cli-layer.md** — CLIHandler with menu loop and all output patterns
- **templates/pyproject.toml.md** — Project config + .gitignore template
- **examples/test-patterns.md** — All 70 tests across 4 files with monkeypatch/capsys patterns

The skill captures the complete "reusable intelligence" — architecture decisions, code templates, test patterns, validation rules, and invariants — so future invocations via `/todo-cli-generator` can reproduce the entire app rapidly.

## Outcome

- Impact: Complete reusable skill encoding all architectural intelligence from the Todo CLI project
- Tests: N/A (skill creation)
- Files: 6 skill files created in .claude/skills/todo-cli-generator/
- Next prompts: /sp.git.commit_pr to commit all work including the skill
- Reflection: Skill captures both the "what" (code templates) and the "why" (design decisions, invariants) for true reusable intelligence

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): Manual verification — skill structure follows Claude Code skill documentation pattern
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Test the skill by invoking /todo-cli-generator in a fresh project
