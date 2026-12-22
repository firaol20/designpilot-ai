# Installation

DesignPilot is an Agent Skill — a directory of markdown knowledge and scripts that AI coding agents load on demand. No build step, no backend, no API keys.

## Quick Install

From a clone of this repository:

```bash
python scripts/install.py            # install for all detected agents
python scripts/install.py --agent claude-code --project   # project-local only
python scripts/install.py --list     # show targets without installing
python scripts/install.py --force    # overwrite an existing install
```

The installer copies `skills/designpilot/` into each agent's skills directory (user-level by default; `--project` adds project-local dirs like `.claude/skills/`). It skips existing installs unless `--force` is passed.

## Manual Installation

Copy the `skills/designpilot/` directory into your agent's skills directory:

| Agent | Skills directory |
|---|---|
| Claude Code | `~/.claude/skills/designpilot/` (project: `.claude/skills/`) |
| Cursor | `.cursor/skills/designpilot/` or via Rules |
| Codex | `~/.codex/skills/` |
| Gemini CLI | `~/.gemini/skills/` |
| Devin | `.devin/skills/` or `~/.config/devin/skills/` |

> Exact paths vary by agent and version — check your agent's documentation for its skills directory convention.

## Verifying Installation

Ask your agent to use DesignPilot on a design task, or check that it can see `skills/designpilot/SKILL.md` in its available skills.

## Requirements

- Any agent supporting the Agent Skills format (SKILL.md + bundled files).
- Python 3.8+ for the optional utility scripts (not required for core functionality).

## Updating

Re-copy the skill directory after pulling updates, or re-run your installation method. The skill is stateless — no migration needed.
