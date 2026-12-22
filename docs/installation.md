# Installation

DesignPilot is an Agent Skill — a directory of markdown knowledge and scripts that AI coding agents load on demand. No build step, no backend, no API keys.

## Install via your agent (easiest)

Paste this prompt into your AI agent — it clones the repo and installs the skill itself:

```text
Install the DesignPilot skill for yourself. Clone https://github.com/firaol20/designpilot-ai and copy the skills/designpilot/ directory into your own skills directory (for example ~/.claude/skills/designpilot for Claude Code, or ~/.config/devin/skills/designpilot for Devin). Make sure SKILL.md ends up inside that folder, then confirm the install worked.
```

## Quick Install (terminal)

```bash
git clone https://github.com/firaol20/designpilot-ai.git
cd designpilot-ai
python scripts/install.py
```

One command after cloning — the installer detects your agents (Claude Code, Codex, Gemini CLI, Devin, Cursor) and copies `skills/designpilot/` into each one's skills directory.

**Options:**

```bash
python scripts/install.py --list                              # show targets, install nothing
python scripts/install.py --agent claude-code --project       # project-local only
python scripts/install.py --force                             # overwrite an existing install
```

The installer installs user-level by default; `--project` adds project-local dirs (`.claude/skills/`, `.devin/skills/`, `.cursor/skills/`). It skips existing installs unless `--force` is passed.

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
