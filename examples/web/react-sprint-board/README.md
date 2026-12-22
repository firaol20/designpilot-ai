# Example: Orbit Sprint Board — React + Tailwind + Vite

A real-framework worked example: the sprint board for "Orbit", a project-management tool, built with **Vite + React 18 + Tailwind CSS v4**. Unlike the single-file HTML examples, this demonstrates the methodology inside an actual project structure — the way the skill gets used in production.

## Files

- `design-brief.md` — Define stage output
- `design-system.md` — Direct stage output (token spec)
- `src/` — implementation: `App.jsx`, `data.js`, `components/` (Header, BoardColumn, TaskCard, Avatar)
- `audit-report.md` — Verify stage output

## What This Demonstrates

- **Component decomposition**: data → presentational components (`TaskCard`, `BoardColumn`, `Avatar`)
- **Tailwind v4 tokens**: `@theme` in CSS-first config — no `tailwind.config.js`
- **Semantic colors as utilities**: priority badges use `bg-down/15 text-down` opacity modifiers
- **Real build**: `npm install && npm run build` passes — verified
- **Dark-first dev-tool direction** per `platforms/web.md` conventions

## Try It

```bash
cd examples/web/react-sprint-board
npm install
npm run dev      # → http://localhost:5173
# or
npm run build && npm run preview
```

## Verified

- `npm run build` — clean production build (32 modules, ~150KB JS gzipped ~48KB)
- Dev server renders: 3 columns, 8 task cards, 62% progress bar, dark theme
- `audit_accessibility.py` on source — clean (JSX-aware rules apply)
