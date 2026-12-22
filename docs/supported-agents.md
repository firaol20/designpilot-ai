# Supported Agents

DesignPilot targets any agent that supports the open **Agent Skills** format. Compatibility is a function of format support, not per-agent customization.

## Status

| Agent | Status | Notes |
|---|---|---|
| Claude Code | ✅ Supported | Native skills directory support |
| Cursor | ✅ Supported | Skills/rules directory support |
| Codex | ✅ Supported | Skills directory support |
| Gemini CLI | ✅ Supported | Skills directory support |
| Devin | ✅ Supported | `.devin/skills/` directory support |
| Others | ⚠️ Untested | Any Agent Skills-compatible agent should work; file paths in the skill are relative |

## Compatibility Notes

- DesignPilot uses **relative paths** for all internal references (`workflows/`, `references/`, etc.) — agents that resolve skill-relative paths correctly will work.
- The Python scripts require Python 3.8+ on PATH but are optional — all core methodology works without them.
- No external APIs, services, or credentials are required.

## Testing

Cross-agent compatibility is verified through the benchmark protocol in `benchmarks/`. Results will be recorded as testing completes.
