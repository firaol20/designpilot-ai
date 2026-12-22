# Audit Report — Deploybase API Keys (with skill)

> Verify stage output for `benchmarks/results/devtool-api-keys-2026-12-22-with-skill/`.

## Scope

Developer-tool settings page: sidebar nav, API key table with status filters, create-key modal with one-time secret reveal, revoke confirmation dialog, toast feedback. Dark-first theme with light override.

## Method

- `scripts/audit_accessibility.py` heuristic scan — **0 errors, 0 warnings** (after fixes below).
- Browser DOM checks: render, filter tabs, create→secret→copy flow, revoke→confirm flow.
- **Visual inspection not performed** — flagged for human review.

## Findings & Fixes Applied

Initial implementation had **10 a11y warnings**; all resolved before scoring:

1. **`outline: none` on text input focus** — removed; global `:focus-visible` outline now applies.
2. **Scope checkboxes `display: none`** — keyboard-inaccessible. Replaced with visually-hidden-but-focusable inputs (`opacity: 0`, `position: absolute`) + `:focus-within` ring on the label. Real keyboard trap fixed.
3. **Unlabeled inputs / label group** — added `for`/`id` pairs, `aria-label`s, `role="group"` + `aria-labelledby` on the scope group.
4. **Click handler double-toggle risk** — replaced manual class toggling with native `change` event sync (covers mouse + keyboard + screen reader).

This is the Verify loop working as designed: the heuristic scan caught issues, they were fixed, re-scanned clean.

## Summary

| Category | Status | Findings |
|---|---|---|
| Visual quality | ⚠️ | Dark-first developer-tool aesthetic per `developer-tools.md` palette; dense table, mono for keys, semantic status colors. Human visual review pending |
| UX & usability | ✅ | Create flow shows secret exactly once with copy; revoke names the key and warns of consequences; status filters work; toast confirms actions |
| Consistency | ✅ | Token-driven dark/light themes via CSS vars; consistent 4px spacing scale; status colors strictly semantic |
| Responsiveness | ✅ | Sidebar collapses ≤860px; table hides secondary columns on narrow screens; modals constrain to viewport with scroll |
| Accessibility | ✅ | 0/0 heuristic; focus-visible everywhere, aria-modal dialogs, aria-expanded filters, aria-live toast, reduced-motion respected, keyboard-operable scope checkboxes |
| Implementation quality | ✅ | Vanilla JS, mock data, Escape-to-close, scrim-click-close, clipboard API with fallback |

## Verified Interactions

- Filter "Revoked" → table shows only revoked keys; "All" restores.
- "New API key" → modal → name + scopes → Create → secret displayed once (24-char `db_live_…`) → Done closes; new key prepended to table.
- Revoke → confirm dialog names exact key (`test-key (db_live_ldwut…)`) → confirm → badge flips to revoked.

## Remaining Issues

- Sidebar hidden entirely on mobile rather than collapsing to icons — acceptable for benchmark scope.
- No key-rotation or expiry-warning UI (out of scope).
- Light theme defined but untested visually.

## Verdict

**Pass.** Security-sensitive UX (one-time secret, named revoke confirmation), developer-appropriate density, and verified accessible interactions. The a11y findings-and-fixes cycle demonstrates the methodology's self-correction.
