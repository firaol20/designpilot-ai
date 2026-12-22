# DesignPilot v0.1.0

First public release — an open Agent Skill that gives AI coding agents a structured UI/UX design methodology instead of generic defaults.

## What's included

**The skill** (`skills/designpilot/`)
- Six-stage workflow: Discover → Define → Direct → Design → Implement → Verify
- 7 reference modules (foundations, visual design, UX, systems, responsive, accessibility, motion)
- Platform guides: web, iOS, Android, Flutter, React Native
- Stack guides: React, Next.js, Tailwind, CSS
- Utility scripts: project inspector, token validator, accessibility auditor
- Stage templates for briefs, design systems, audit reports

**Knowledge base** — 34 files
- 10 UX patterns, 11 component specs, 5 color systems, 3 typography guides, 5 layouts

**Benchmarks** — 5-task suite, 10 recorded runs
- Paired with/without-skill evaluation across fintech, devtools, B2B SaaS, ecommerce, consumer mobile
- Mean delta: **+48.2 points** with the skill (42.8 → 91.0)
- Independent validation protocol included for third-party reproduction

**Examples**
- Web: Meridian SaaS landing (editorial direction), Orbit sprint board (React + Tailwind + Vite — real build verified)
- Mobile: Steady habit tracker (HTML), SwiftUI habit detail (native iOS)
- Before/after: ecommerce product page case study

**Tooling**
- `scripts/install.py` — one-command install across Claude Code, Codex, Gemini CLI, Devin, Cursor

## Honest limitations

- All benchmark runs are self-evaluated by one agent — independent validation invited via `benchmarks/independent-validation/`
- SwiftUI example is unverified (no macOS toolchain in CI)
- Visual quality scores carry "pending human review" caveats where noted

## Install

```bash
git clone https://github.com/firaol20/designpilot-ai
python scripts/install.py
```
