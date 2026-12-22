# Changelog

All notable changes to DesignPilot are documented here. Format follows [Keep a Changelog](https://keepachangelog.com/); versioning is semver-ish (skill content may change without a version bump — see tags).

## [Unreleased]

## [v0.1.0] — 2026-12-22

### Added

- Core skill: orchestrator `SKILL.md` + six-stage workflows (Discover → Define → Direct → Design → Implement → Verify)
- 7 reference modules, 5 platform guides, 4 stack guides
- Utility scripts: `inspect_project.py`, `validate_tokens.py`, `audit_accessibility.py`
- Stage templates (design brief, design system, audit report)
- Knowledge base: 34 files — 10 patterns, 11 components, 5 color systems, 3 typography guides, 5 layouts
- Benchmark suite: 5 tasks, 10 paired runs, mean delta +48.2 points with skill
- Examples: Meridian landing page, Orbit sprint board (React + Tailwind + Vite), Steady habit tracker (web + SwiftUI), ecommerce before/after case study
- `scripts/install.py` — cross-agent installer (Claude Code, Codex, Gemini CLI, Devin, Cursor)
- Independent validation protocol for third-party benchmark reproduction
- CI: syntax checks + accessibility audits on examples and with-skill outputs

[v0.1.0]: https://github.com/firaol20/designpilot-ai/releases/tag/v0.1.0
