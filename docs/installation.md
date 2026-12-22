# Installation

DesignPilot is an Agent Skill — a directory of markdown knowledge and scripts that AI coding agents load on demand. No build step, no backend, no API keys.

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
