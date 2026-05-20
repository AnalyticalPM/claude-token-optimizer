# CLAUDE.md — Claude Token Optimizer

This repository is a collection of custom Claude Code skills designed to eliminate token waste, prevent context bloat, and enforce disciplined engineering behavior in AI coding sessions.

## Repository Purpose

Standard Claude Code sessions produce verbose, chatty output — thousands of tokens of preamble, repeated code dumps, and exploratory guessing. The skills in this repo replace that behavior with a structured, API-driven development loop. Measured token savings range from 76% to 93% depending on the protocol used.

## Repository Structure

```
claude-token-optimizer/
├── antigravity/
│   └── SKILL.md              # Antigravity Protocol V1
├── antigravity2.0/
│   └── SKILL.md              # Antigravity Protocol V2.0 (recommended for daily use)
├── ultimate-protocol/
│   └── SKILL.md              # Ultimate Protocol Simulator (pipelines/automation)
├── README.md
└── LICENSE                   # MIT
```

## The Three Protocols

### Antigravity Protocol V1 (`antigravity/SKILL.md`)

The foundational protocol. Enforces three operating modes and a strict tool hierarchy.

**Trigger phrase:** "Activate Antigravity Protocol"

**Key rules:**
- No terminal commands (`cat`, `grep`, `sed`, `ls`) for file reading or editing
- Chunk-based edits only — never dump full file contents
- Ambiguous requests stop and ask; they never guess
- No preamble ("I understand you want to...") — output the tool call and say "Done"

**Three modes:**
| Mode | Trigger | Behavior |
|------|---------|----------|
| A — Investigatory | "How does X work?", "Where is Y?" | Silent search, short answer only |
| B — Fast Path | Small, specific changes | Find line numbers → precise replace → "Change applied" |
| C — Planning Mode | Large features, refactors | Research silently → create `implementation_plan.md` → halt for approval → execute with `task.md` checklist |

**Tool priority (highest to lowest):**
1. `view_file` / `grep_search`
2. `replace_file_content` / `multi_replace_file_content`
3. `write_to_file` (new files only)
4. Terminal (`run_command`) — only for tests, servers, package installs

---

### Antigravity Protocol V2.0 (`antigravity2.0/SKILL.md`)

The improved version. Adds artifact-first output, persistent memory, and a mandatory verification phase.

**Trigger phrase:** "Activate Antigravity Protocol" (same as V1; V2.0 supersedes it when installed)

**New in V2.0 vs V1:**
- **Artifact-first output:** Substantial text (100+ lines of code, logs, plans) is written to local `.md` files rather than printed to chat
- **Persistent memory:** After any Mode C task, create or append to `system_architecture.md` to preserve design decisions across sessions. Always read this file before starting a new Mode C plan
- **Verification phase:** Before reporting completion, run the build/test command (`npm run build`, `flutter test`, etc.) — only ship clean builds
- YAML frontmatter with `name` and `description` fields drives Claude's auto-trigger logic

**Mode C flow (V2.0):**
1. Silent research phase — no code changes
2. Create `implementation_plan.md` with `[NEW]` / `[MODIFY]` / `[DELETE]` annotations
3. Halt for user approval
4. Create `task.md` checklist; execute diffs and tick items as you go
5. Run verification command; only then end the turn

**Token savings vs baseline:** ~81%

---

### Ultimate Protocol Simulator (`ultimate-protocol/SKILL.md`)

For automated pipelines and CI where human readability is irrelevant.

**Trigger phrase:** "Use Ultimate Mode" / "max efficiency" / "binary mode" / "zero English output"

**Absolute constraints:**
- No conversational text whatsoever — no greetings, no explanations, no markdown prose
- Every response is a single minified JSON block:
  ```json
  {
    "status": "success | failed_needs_review",
    "files_mutated": ["list", "of", "files"],
    "tool_calls_made": 4,
    "tests_passed": true
  }
  ```
- **Sandbox rule:** Complex logic is written to a scratch file, verified with `flutter analyze` / `flutter test`, fixed silently if failing, and only committed once the analyzer passes

**Token savings vs baseline:** ~93%

---

## Installing a Skill

Skills are Markdown files placed in Claude Code's skills directory:

| OS | Path |
|----|------|
| Windows | `C:\Users\<YourName>\.claude\skills\<skill-name>\SKILL.md` |
| Mac / Linux | `~/.claude/skills/<skill-name>/SKILL.md` |

Steps:
1. Create the skill folder (e.g., `~/.claude/skills/antigravity/`)
2. Copy the `SKILL.md` from the relevant folder in this repo into that folder
3. Open Claude Code and activate with the trigger phrase

Install only one Antigravity version at a time. V2.0 is a strict superset of V1.

---

## Choosing a Protocol

| Protocol | Speed | Output style | Best for |
|----------|-------|--------------|----------|
| No skill (baseline) | Slowest | Verbose chat | — |
| Antigravity V1 | Fast | Human-readable | Daily coding |
| Antigravity V2.0 | Fast | Human-readable + local artifacts | Large tasks, teams |
| Ultimate Simulator | Fastest | Machine JSON only | CI pipelines, automation |

When in doubt, use **Antigravity V2.0** — it covers all task sizes, preserves architectural memory, and keeps chat clean without sacrificing readability.

---

## Development Conventions for This Repo

### Skill file format

Each `SKILL.md` should start with YAML frontmatter (V2.0 style):

```yaml
---
name: <kebab-case-skill-name>
description: <When Claude should auto-activate this skill. Be specific about triggers.>
---
```

The `description` field is what Claude Code uses to decide when to invoke the skill automatically — write it to be unambiguous and trigger-specific.

### Adding a new protocol

1. Create a new folder at the repo root with a descriptive name (e.g., `my-protocol/`)
2. Add `SKILL.md` inside it with proper YAML frontmatter
3. Update `README.md` — add a row to the Mode Selection Guide and Token Savings tables
4. Update this file's protocol section and the choosing-a-protocol table

### What not to add

- Do not add project-specific logic inside a skill file — skills must be portable across any codebase
- Do not add conversational filler text to skill files — every line burns tokens
- Do not create duplicate skills for the same trigger without a measurable improvement

### Branch and commit conventions

- Feature branch names follow `claude/<short-description>-<id>` (set by the automated harness)
- Commit messages are imperative, present-tense: "Add V2.0 artifact directive", not "Added..."
- One logical change per commit

---

## Key Files Reference

| File | Purpose |
|------|---------|
| `antigravity2.0/SKILL.md` | Primary recommended skill |
| `ultimate-protocol/SKILL.md` | Zero-output pipeline skill |
| `README.md` | Public-facing overview and benchmark table |
| `CLAUDE.md` | This file — AI assistant onboarding guide |

Files created at runtime by the skills (in the user's project, not this repo):

| File | Created by | Purpose |
|------|-----------|---------|
| `implementation_plan.md` | Antigravity V2.0 Mode C | Change plan awaiting approval |
| `task.md` | Antigravity V2.0 Mode C | Execution checklist |
| `system_architecture.md` | Antigravity V2.0 | Persistent architectural memory |
