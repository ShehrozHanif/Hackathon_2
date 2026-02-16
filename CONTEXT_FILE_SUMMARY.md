# CLAUDE.md Context Files — Complete LLM Reference Guide

## The Problem: Context Friction

LLMs (Claude, ChatGPT, Gemini) are **stateless** — they have zero memory between sessions. Every new session starts completely blank. The "continuous conversation" you see is an illusion: the CLI tool re-sends your entire chat history with each message. The LLM reads everything fresh every time.

This means every new session, you'd have to re-explain your tech stack, directory structure, conventions, and project details. This is **context friction** — a productivity killer.

## The Solution: CLAUDE.md

**CLAUDE.md is a markdown file in your project root that Claude Code automatically loads at the start of every session.** It gives your AI companion persistent project context without you repeating anything.

- **One-time setup** (10-15 minutes)
- **Automatic benefit** every session forever
- Placed in project root (same level as `.git`, `package.json`, `pyproject.toml`)
- Must be named exactly `CLAUDE.md` (case-sensitive)
- Auto-loads when you run `claude` in that directory

### How It Works

```
You start Claude Code in project directory
    ↓
Claude Code detects CLAUDE.md in project root
    ↓
Loads it into context automatically
    ↓
Claude immediately understands your project
    ↓
No re-explaining needed
```

### The Core Insight

Your **file system IS the memory**. Instead of stuffing everything into conversation history, Claude Code reads your actual project files. CLAUDE.md is the orientation guide Claude reads first.

```
Stateless LLM + File System Access = Persistent state through your actual files
```

---

## What Goes Into CLAUDE.md (6 Sections)

### 1. Project Overview
What does your project do? What problem does it solve? (1-2 sentences)

### 2. Technology Stack
Languages, frameworks, databases, key dependencies. (bulleted list)

### 3. Directory Structure
Show the layout so Claude understands where code lives. (tree diagram)

### 4. Coding Conventions
Style, naming, patterns your team follows. (bulleted list)

### 5. Key Commands
Common commands to run, test, deploy the project. (list)

### 6. Important Notes
Gotchas, dependencies, security considerations. (list)

### Example CLAUDE.md

```markdown
# Project Overview
A Python FastAPI web application for internal business workflows

# Tech Stack
- Python 3.13
- FastAPI 0.104
- PostgreSQL 15
- SQLAlchemy 2.0

# Directory Structure
app/
├── models/          # SQLAlchemy models
├── routes/          # API endpoints
├── middleware/      # Custom middleware (auth)
└── tests/           # Pytest test files
alembic/             # Database migrations

# Coding Conventions
- Type hints required on all functions
- Google-style docstrings
- Custom auth: @require_auth, @require_admin decorators
- All auth logic in middleware/auth.py
- NO third-party auth libraries (company policy)
- JWT tokens in httpOnly cookies

# Key Commands
- Run app: `uvicorn app.main:app --reload`
- Run tests: `pytest`
- Run migrations: `alembic upgrade head`
- Create migration: `alembic revision --autogenerate -m "description"`

# Important Notes
- Database migrations MUST be reviewed before merge
- All endpoints require authentication except /health
```

---

## How to Create CLAUDE.md

### Step 1: Ask Claude to Generate It
```
"Help me create a CLAUDE.md file for this project.
What are the main sections I should include, and can you generate
a template based on what you see in the codebase?"
```
Claude analyzes your actual files and proposes a CLAUDE.md based on your real project.

### Step 2: Review and Refine
Claude's output is a starting point. Verify accuracy. Add team-specific details Claude can't know.

### Step 3: Save the File
Save as `CLAUDE.md` in project root.

### Step 4: Verify Auto-Loading
Exit Claude Code. Start a new session. Ask: "What's the tech stack for this project?" If Claude answers correctly without you telling it — CLAUDE.md loaded successfully.

---

## Collaborative Refinement (Three Roles Framework)

CLAUDE.md improves through back-and-forth conversation:

### AI as Teacher (Claude teaches you)
```
You: "Review my CLAUDE.md. What sections am I missing?"
Claude: "You're missing Directory Structure, Coding Conventions,
        Key Commands, Database Info..."
```
Claude teaches you what good CLAUDE.md structure looks like.

### AI as Student (You teach Claude)
```
You: "Our team uses custom auth pattern. All auth goes through
     middleware/auth.py. We use @require_auth decorators.
     No third-party auth libraries."
```
You teach Claude your team's specific constraints and patterns.

### AI as Co-Worker (Converge together)
```
You: "How should we organize database files?"
Claude: "Two patterns: separated or grouped. Which matches your team?"
You: "Option 1 — we separate concerns."
```
Neither had the full picture. Through conversation, you converge on the right answer.

---

## AGENTS.md — The Universal Standard

### What Is It?
AGENTS.md is a universal markdown file that works across **ALL** AI coding tools (Cursor, GitHub Copilot, Gemini CLI, Devin, etc.). Created by OpenAI, now under the Linux Foundation's **Agentic AI Foundation (AAIF)**.

Adopted by 60,000+ open source projects.

### AGENTS.md vs CLAUDE.md

| Content | AGENTS.md | CLAUDE.md |
|---|---|---|
| Project overview | Yes | Reference @AGENTS.md |
| Tech stack | Yes | Reference @AGENTS.md |
| Directory structure | Yes | Reference @AGENTS.md |
| Coding conventions | Yes | Reference @AGENTS.md |
| Key commands | Yes | Reference @AGENTS.md |
| Claude-specific skills | No | Yes |
| MCP server configs | No | Yes |
| Subagent definitions | No | Yes |
| Hooks configuration | No | Yes |

**Simple rule:** Universal project context → AGENTS.md. Claude Code features → CLAUDE.md.

### Best Practice: Use Both

```
your-project/
├── CLAUDE.md      # Claude-specific instructions + references AGENTS.md
├── AGENTS.md      # Universal context for any AI agent
├── src/
└── ...
```

In your CLAUDE.md:
```markdown
# Project Context
See @AGENTS.md for universal project guidelines.

## Claude-Specific Instructions
[Skills, hooks, MCP configs, etc.]
```

This gives you:
- **Portability** — Any AI agent understands your project via AGENTS.md
- **Depth** — Claude Code gets rich context via CLAUDE.md
- **No duplication** — Common info in AGENTS.md, Claude-specific in CLAUDE.md

---

## Troubleshooting

| Problem | Solution |
|---|---|
| CLAUDE.md not loading | Check: named exactly `CLAUDE.md` (case-sensitive), in project root, restarted session, file not empty |
| Unsure what to include | Ask: "Does Claude need this to give good suggestions?" If yes → include it |
| File size concerns | Typical CLAUDE.md is 1-3 KB. Context is cheap; clarity saves repeated explanations |

---

## Key Principles

1. **LLMs are stateless** — No memory between sessions. CLAUDE.md solves this.
2. **File system as memory** — Your code files ARE the persistent state. CLAUDE.md is the orientation guide.
3. **Specify once, benefit always** — 10-15 minutes of setup provides automatic context loading forever.
4. **Iterative refinement** — Start with a draft, improve through AI review + your domain knowledge.
5. **Universal + Specialized** — AGENTS.md for all AI tools, CLAUDE.md for Claude-specific features.
6. **Project-wide only** — CLAUDE.md is for project context, NOT individual task instructions.
