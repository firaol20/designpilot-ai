# DesignPilot

**Design intelligence for AI coding agents.**

DesignPilot teaches AI agents to think like designers — helping them create better, more usable, more consistent, and more distinctive web and mobile interfaces.

> We are not teaching AI how to write prettier CSS. We are teaching AI how to make better design decisions.

## The Problem

AI can write code, but writing code doesn't automatically mean understanding design. Agents generate generic layouts, inconsistent spacing, inaccessible interfaces, and aesthetics that look AI-generated because they are.

## The Solution

DesignPilot is an open-source **Agent Skill** that gives AI coding agents:

- **Knowledge** — design foundations, visual design, UX principles, design systems, platform conventions, and interaction/motion guidance
- **Methodology** — a six-stage workflow: Discover → Define → Direct → Design → Implement → Verify
- **Tools** — lightweight utilities for project inspection, token validation, and accessibility audits
- **Quality engine** — evidence-based verification that inspects the rendered result, not just the code

## Key Principles

- **Portable** — works with any Agent Skills-compatible agent (Claude Code, Cursor, Codex, Gemini CLI, Devin, and others)
- **Modular** — agents load only the knowledge their task requires (progressive disclosure)
- **Self-improving** — agents evaluate generated interfaces, identify problems, and iterate
- **Evidence-based** — decisions grounded in project inspection; verification of rendered output, not assumptions
- **Framework-independent** — core principles separate from platform/stack-specific guidance

## How It Works

```
Request → Classify → Discover → Define → Direct → Design → Implement → Verify → Report
```

| Stage | What happens |
|---|---|
| **Discover** | Inspect the project: stack, structure, existing design system, constraints |
| **Define** | Establish requirements: users, goals, scope, success criteria |
| **Direct** | Set visual direction: identity, typography, color, spacing, motion |
| **Design** | Plan the interface: hierarchy, components, states, responsive behavior |
| **Implement** | Build with the project's existing technology and conventions |
| **Verify** | Inspect the rendered result, fix problems, report honestly |

## Repository Structure

```
designpilot-ai/
├── skills/designpilot/          # The installable skill
│   ├── SKILL.md                 # Orchestrator & methodology router
│   ├── workflows/               # Six-stage workflow files
│   ├── references/              # Core knowledge modules
│   ├── platforms/               # Platform conventions (web, iOS, Android, Flutter, RN)
│   ├── stacks/                  # Framework guidance (React, Next.js, Tailwind, CSS)
│   ├── scripts/                 # Python utilities (inspect, validate, audit)
│   └── assets/templates/        # Stage output templates
├── knowledge/                   # Extended knowledge base (patterns, components, etc.)
├── examples/                    # Worked examples (web, mobile, before-after)
├── benchmarks/                  # Benchmark tasks, rubric, and results
└── docs/                        # Architecture, roadmap, installation, agents
```

## Installation

**Easiest — paste this prompt into your AI agent** (Claude Code, Devin, Cursor, Codex, Gemini CLI — any of them):

```text
Install the DesignPilot skill for yourself. Clone https://github.com/firaol20/designpilot-ai and copy the skills/designpilot/ directory into your own skills directory (for example ~/.claude/skills/designpilot for Claude Code, or ~/.config/devin/skills/designpilot for Devin). Make sure SKILL.md ends up inside that folder, then confirm the install worked.
```

The agent clones the repo and places the skill where it belongs — no terminal needed.

**Or install from your terminal:**

```bash
git clone https://github.com/firaol20/designpilot-ai.git
cd designpilot-ai
python scripts/install.py
```

That installs for all detected agents at once. Options:

```bash
python scripts/install.py --list                 # preview targets
python scripts/install.py --agent claude-code    # one agent only
python scripts/install.py --project              # also install project-locally
python scripts/install.py --force                # overwrite existing install
```

**Or copy manually** — drop the `skills/designpilot/` folder into your agent's skills directory:

| Agent | Paste the folder here (user-level) | Or project-level |
|---|---|---|
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| Codex | `~/.codex/skills/` | — |
| Gemini CLI | `~/.gemini/skills/` | — |
| Devin | `~/.config/devin/skills/` | `.devin/skills/` |
| Cursor | — | `.cursor/skills/` |

It worked when `<that path>/designpilot/SKILL.md` exists. No dependencies, API keys, or backend required for v0.1.0.

## Usage

Once installed, any design task triggers the methodology:

- "Build a landing page for..." → full six-stage workflow
- "Improve this dashboard" → discovery + redesign
- "Audit this website" → discovery + verification report
- "Create a Flutter screen" → platform-specific workflow

## Benchmarks

We measure whether DesignPilot improves outcomes — with and without the skill, scored against a structured rubric. See [benchmarks/](benchmarks/) for tasks and methodology.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Knowledge contributions (patterns, components, color systems) are especially welcome.

## License

Apache-2.0 — see [LICENSE](LICENSE).

## Status

v0.1.0 — foundation release. Methodology and core knowledge complete; extended knowledge base and benchmarks in progress. See [docs/roadmap.md](docs/roadmap.md).
