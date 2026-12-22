# Audit Report — Orbit Sprint Board (React example)

> Verify stage output for `examples/web/react-sprint-board/`.

## Scope

Vite + React 18 + Tailwind v4 sprint board: header with sprint progress, 3 board columns, 8 task cards, avatars, priority badges. Dark-first dev-tool theme.

## Method

- `npm install` + `npm run build` — **production build passes** (32 modules).
- Dev server + browser DOM verification: columns, cards, progress bar, theme.
- `audit_accessibility.py` on `src/` — 0 errors / 0 warnings.
- **Visual inspection not performed** — flagged for human review.

## Summary

| Category | Status | Findings |
|---|---|---|
| Visual quality | ⚠️ | Dark instrument-panel direction; surface-step elevation (no shadows); semantic color rationed. Human review pending |
| UX & usability | ✅ | Board metaphor clear; counts per column; priority/labels/assignee scannable; horizontal scroll preserves lanes on narrow screens |
| Consistency | ✅ | Token-driven via `@theme`; consistent card anatomy; mono reserved for IDs |
| Responsiveness | ✅ | Fixed-width columns + overflow-x scroll; header wraps; verified at desktop width |
| Accessibility | ✅ | 0/0 scan; `role="progressbar"` with aria values; `aria-label` on columns; `title`+`aria-label` on avatars; focus-visible ring |
| Implementation quality | ✅ | **Real build passes**; idiomatic component decomposition; mock data isolated in `data.js` |

## Verified

- Build: `vite build` succeeds — 149KB JS (48KB gzip), 10.8KB CSS.
- Render: 3 `<section>` columns, 8 `<article>` cards, progressbar `aria-valuenow=62`, body bg `#0F1216`.
- A11y scan on JSX sources: clean.

## Minor Findings

- No drag-and-drop (explicitly out of scope) — cards are static.
- No tests (example scope).
- Column count pills and card counts verified visually via DOM.

## Verdict

**Pass.** This is the first example proving the stack guides work in a real project: the React/Tailwind conventions (component decomposition, `@theme` tokens, utility-first styling) are applied correctly and the project builds cleanly. It answers the "does this work outside single-file HTML?" question with evidence.
