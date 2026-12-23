# DesignPilot Knowledge Base

Curated design knowledge that grows beyond the skill's core references. While `skills/designpilot/references/` holds the essential working knowledge loaded on demand, `knowledge/` holds deeper, specialized material: proven patterns, component recipes, typography systems, color systems, and layout solutions.

## Organization

| Directory | Contents |
|---|---|
| `patterns/` | Reusable UX/UI patterns: navigation structures, data display, onboarding flows, error recovery |
| `components/` | Component specifications: anatomy, states, variants, usage rules, code examples |
| `typography/` | Typeface pairings, scale systems, editorial techniques, multi-language typography |
| `color-systems/` | Palette constructions for specific domains: fintech, healthcare, developer tools, ecommerce |
| `layouts/` | Page and screen layout solutions: dashboards, settings, detail views, forms, empty states |
| `ux/` | UX fundamentals: usability criteria, UX quality factors, research methods, interaction design, mobile web, data visualization |
| `design-systems/` | Design system craft: visual language, component architecture, rollout/adoption, system health and governance |

## Conventions

- One topic per file. Filename describes the topic: `patterns/command-palette.md`, `color-systems/fintech-dark.md`.
- Every file should state: when to use it, when NOT to use it, and a concrete example.
- Knowledge files are descriptive guidance for agents — they should explain reasoning, not just rules.
- All content must be original or properly licensed/credited.

## Relationship to References

- `references/` = principles and rules the skill loads for every relevant task.
- `knowledge/` = deeper material loaded when a task specifically matches a topic.
- When a knowledge file proves broadly useful, promote its essence into a reference file.
