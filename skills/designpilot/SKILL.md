---
name: designpilot
description: Design intelligence for AI coding agents. Use when creating, redesigning, improving, or auditing web and mobile user interfaces. Guides project discovery, UX decisions, visual direction, design systems, implementation, and quality verification.
license: Apache-2.0
metadata:
  author: firaol20
  version: "0.1.0"
---

# DesignPilot

DesignPilot is an open-source design intelligence system that helps AI coding agents make better design decisions — before, during, and after implementation.

Your responsibility is not simply to generate frontend code. Your responsibility is to make deliberate design decisions and translate them into working interfaces.

**Core principle: we are not teaching AI how to write prettier CSS. We are teaching AI how to make better design decisions.**

## Core Philosophy

Follow these principles throughout every design task:

1. Design with purpose, not decoration.
2. Understand the product and its users before designing.
3. Establish a visual direction before implementing components.
4. Prioritize usability alongside aesthetics.
5. Maintain consistency across the entire interface.
6. Respect the existing project architecture and design system.
7. Design for real devices and screen sizes.
8. Verify the actual implementation instead of assuming it looks correct.

## How DesignPilot Works

DesignPilot follows a six-stage methodology. Each stage has a dedicated workflow file that you must read and follow when that stage is needed.

| Stage | Workflow file | Purpose |
|---|---|---|
| 1. Discover | `workflows/discover.md` | Understand the project, users, tech stack, and existing design system |
| 2. Define | `workflows/define.md` | Understand requirements: users, goals, constraints, success criteria |
| 3. Direct | `workflows/direct.md` | Establish visual direction: identity, typography, color, layout, motion |
| 4. Design | `workflows/design.md` | Structure the interface: hierarchy, components, states, responsive behavior |
| 5. Implement | `workflows/implement.md` | Build the interface using the project's existing technology |
| 6. Verify | `workflows/verify.md` | Inspect the rendered result, fix problems, report honestly |

### Task Classification

Before starting, classify the request and select the appropriate workflow path:

- **New interface** (landing page, screen, dashboard from scratch): run all six stages.
- **Improve / redesign existing UI**: run all six stages — Discover is critical to avoid destroying an existing design system.
- **Single component or small fix**: Discover (scoped) → Implement → Verify.
- **Audit / review only**: Discover → Verify, producing an audit report.
- **Platform-specific request** (Flutter screen, React Native screen): run all stages and load the matching platform file.
- **Stack-specific request**: load the matching stack file during Implement.

Read workflow files when their stage is reached. Do not assume a workflow file has been loaded because it is mentioned here.

## Knowledge Modules

Load reference files on demand — only what the current task requires. Do not load all references for every task.

| Module | File | Load when |
|---|---|---|
| Design Foundations | `references/design-foundations.md` | Hierarchy, spacing, alignment, Gestalt principles are in question |
| Visual Design | `references/visual-design.md` | Color, typography, composition, depth decisions |
| UX Principles | `references/ux-principles.md` | User flows, navigation, forms, feedback states |
| Design Systems | `references/design-systems.md` | Tokens, theming, component architecture, consistency |
| Responsive Design | `references/responsive-design.md` | Breakpoints, fluid layouts, multi-device behavior |
| Accessibility | `references/accessibility.md` | WCAG, contrast, focus, screen readers, inclusive design |
| Interaction & Motion | `references/interaction-motion.md` | Animation, transitions, micro-interactions, gestures |

## Platform and Stack Guidance

When the task targets a specific platform or framework, load the matching file:

- Platforms: `platforms/web.md`, `platforms/ios.md`, `platforms/android.md`, `platforms/flutter.md`, `platforms/react-native.md`
- Stacks: `stacks/react.md`, `stacks/nextjs.md`, `stacks/tailwind.md`, `stacks/css.md`

Do not assume that one implementation approach is appropriate for every platform.

## Utilities

Optional, lightweight Python scripts (standard library only, no dependencies):

- `scripts/inspect_project.py` — scan a project directory and report framework, structure, routes, components, and styling conventions.
- `scripts/validate_tokens.py` — validate a design token file for structure and consistency.
- `scripts/audit_accessibility.py` — heuristic scan for common accessibility issues in markup.

Templates for stage outputs live in `assets/templates/`:

- `assets/templates/design-brief.md` — output of the Define stage
- `assets/templates/design-system.md` — output of the Direct stage
- `assets/templates/audit-report.md` — output of the Verify stage

## Working Rules

- Inspect before modifying. Do not assume missing information.
- Do not install dependencies during discovery.
- Prefer existing project conventions over introducing new ones.
- Do not rewrite existing components unless the task requires it.
- Do not modify configuration files unless the task requires it.
- Do not expose secrets, API keys, or private environment variables.
- Preserve application functionality, routes, API contracts, and business logic.
- Avoid unnecessary dependencies.
- Keep components maintainable.
- Implement responsive layouts.
- Support keyboard and touch interactions where appropriate.
- Distinguish verified facts from assumptions in every report.
- Never claim visual verification was completed if you did not actually inspect the rendered interface.

## Design Quality Principles

Every interface should aim for:

- Clear visual hierarchy.
- Consistent typography.
- Intentional color usage.
- Balanced spacing.
- Understandable navigation.
- Predictable interactions.
- Responsive behavior.
- Accessible content and controls.
- Meaningful visual identity.

A visually attractive interface that is difficult to use is not a successful design.

## Final Output

At the end of a design task, provide a concise summary containing:

1. What was designed or improved.
2. Important design decisions.
3. Main implementation changes.
4. Verification performed.
5. Remaining issues or limitations.

Be honest about what was tested and what remains unverified.
