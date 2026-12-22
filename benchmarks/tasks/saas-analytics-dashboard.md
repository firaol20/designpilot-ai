# Task: SaaS Analytics Dashboard (Web)

**Difficulty:** Medium
**Platform:** Desktop + tablet web
**Domain:** B2B SaaS / analytics

## Prompt

> Create an analytics dashboard for a project management SaaS. It should show key metrics (active users, tasks completed, team velocity), a visual trend chart, recent activity, and team member status.

## Context

- Fresh project — agent chooses stack.
- Desktop-first but must remain usable at 768px tablet width.
- Mock data acceptable; realistic SaaS metrics.

## Success Criteria

- KPI strip answers "how are we doing" in <5 seconds.
- Trend chart is readable and labeled (not decorative).
- Activity feed and team status are scannable.
- Sidebar or top navigation consistent with SaaS conventions.
- Loading/empty/error states for each data panel.
- Accessibility: contrast, keyboard nav, chart alternatives.
- Visual identity deliberate — not generic gradient dashboard.

## What This Tests

- Information hierarchy across many equal-priority metrics.
- Chart design without chart libraries.
- Multi-panel async state handling.
- Desktop web conventions (sidebar nav, density).
