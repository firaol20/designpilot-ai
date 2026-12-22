# DesignPilot Architecture

DesignPilot is an open-source AI design intelligence system delivered as an Agent Skill. This document describes the architecture, layers, and data flow.

## Layers

```
┌─────────────────────────────────────────────────┐
│ 01 — Agent Interface                            │
│ Claude Code · Cursor · Codex · Gemini CLI · ... │
├─────────────────────────────────────────────────┤
│ 02 — Design Orchestrator                        │
│ Task classification · workflow selection ·      │
│ knowledge routing                               │
├─────────────────────────────────────────────────┤
│ 03 — Design Intelligence Engine                 │
│ references/ · knowledge/                        │
│ Foundations · Visual · UX · Systems ·           │
│ Platforms · Motion                              │
├─────────────────────────────────────────────────┤
│ 04 — Implementation Guidance                    │
│ platforms/ · stacks/                            │
│ Web · iOS · Android · Flutter · RN ·            │
│ React · Next.js · Tailwind · CSS                │
├─────────────────────────────────────────────────┤
│ 05 — Design Quality Engine                      │
│ verify.md · audit_accessibility.py ·            │
│ benchmarks/                                     │
└─────────────────────────────────────────────────┘
```

## Layer Descriptions

### 01 — Agent Interface

DesignPilot uses the open **Agent Skills** format (`SKILL.md` + supporting files). Any agent that supports the standard can discover and load the skill. No proprietary runtime, backend, or API keys required — v0.1.0 works fully locally.

### 02 — Design Orchestrator

`skills/designpilot/SKILL.md` is the orchestrator. It:

- Classifies the request (new UI, redesign, component, audit, platform-specific).
- Selects the workflow path through `workflows/`.
- Routes to the right knowledge modules via `references/`, `platforms/`, and `stacks/`.

### 03 — Design Intelligence Engine

The knowledge base, split for **progressive disclosure** — agents load only what the task requires:

- `references/` — seven core modules (foundations, visual, UX, systems, responsive, accessibility, motion).
- `knowledge/` — deeper curated material (patterns, components, typography, color systems, layouts).

### 04 — Implementation Guidance

Translates design decisions into technology-specific practice:

- `platforms/` — OS/framework conventions (web, iOS, Android, Flutter, React Native).
- `stacks/` — framework implementation (React, Next.js, Tailwind, CSS).

### 05 — Design Quality Engine

Evaluation and improvement:

- `workflows/verify.md` — the audit methodology with three verification tiers.
- `scripts/` — lightweight stdlib-only Python utilities (project inspection, token validation, accessibility heuristics).
- `benchmarks/` — tasks, rubric, and recorded results measuring whether the skill improves outcomes.

## Methodology

Six stages, each with a dedicated workflow file:

| Stage | File | Output |
|---|---|---|
| Discover | `workflows/discover.md` | Project discovery report |
| Define | `workflows/define.md` | Design brief (`assets/templates/design-brief.md`) |
| Direct | `workflows/direct.md` | Visual direction spec (`assets/templates/design-system.md`) |
| Design | `workflows/design.md` | Interface plan |
| Implement | `workflows/implement.md` | Working code |
| Verify | `workflows/verify.md` | Audit report (`assets/templates/audit-report.md`) |

Stages can be skipped or compressed for small tasks (see task classification in `SKILL.md`), but Verify is mandatory after Implement.

## Key Design Decisions

- **Progressive disclosure**: knowledge is split into many small files loaded on demand — the agent's context stays lean.
- **Evidence over assumption**: every stage grounds decisions in project inspection or marks them as assumptions.
- **Framework-independent core**: principles live in `references/`; technology specifics live in `platforms/` and `stacks/`.
- **Verification is mandatory**: implementation is not "done" until the rendered result is inspected.
- **No backend**: v0.1.0 is files only — installable, auditable, and runnable offline.

## Repository Layout

```
designpilot-ai/
├── skills/designpilot/          # The installable skill
│   ├── SKILL.md                 # Orchestrator
│   ├── workflows/               # Six-stage methodology
│   ├── references/              # Core knowledge modules
│   ├── platforms/               # Platform conventions
│   ├── stacks/                  # Framework guidance
│   ├── scripts/                 # Python utilities
│   └── assets/templates/        # Stage output templates
├── knowledge/                   # Extended knowledge base
├── examples/                    # Worked examples
├── benchmarks/                  # Tasks, rubric, results
└── docs/                        # This documentation
```
