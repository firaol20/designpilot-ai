# Design Brief — Orbit Sprint Board (React + Tailwind)

> Worked example in a real framework stack — proves the stack guides (`stacks/react.md`, `stacks/tailwind.md`) in an actual project structure, not a single-file demo.

## Objective

Build the sprint board view for "Orbit", a project-management tool. Three columns (To do / In progress / Done), task cards with priority/labels/assignee, sprint progress header.

## Users

- **Primary user:** Engineering manager scanning sprint state — daily check-ins, dense information tolerance.
- **Context:** Desktop browser, often alongside standup; needs board state in seconds.
- **User goal:** See what's moving, what's stuck, who's loaded.

## Scope

**In stack:** Vite + React 18 + Tailwind CSS v4 (`@tailwindcss/vite`), component decomposition (`Header`, `BoardColumn`, `TaskCard`, `Avatar`), mock data module.

**In scope (design):** Dark-first dev-tool aesthetic, token-driven theme via `@theme`, priority badges, label chips, avatar initials, progress bar.

**Out of scope:** Drag-and-drop, real data, routing, state management beyond `useState`, tests.

## Success Criteria

- [ ] Real Vite project that builds (`npm run build` passes)
- [ ] Components decomposed idiomatically (data → presentational components)
- [ ] Design tokens via Tailwind `@theme`, not arbitrary values
- [ ] Dark theme is deliberate, not default
- [ ] Semantic HTML, keyboard-focusable, AA contrast
- [ ] Responsive: columns scroll horizontally on narrow screens

## Assumptions

- 8 mock tasks across 3 columns, 4 team members.
- Read-only board (no mutations) — interaction depth deferred.
