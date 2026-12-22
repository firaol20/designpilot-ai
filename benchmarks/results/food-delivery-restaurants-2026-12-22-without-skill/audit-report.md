# Audit Report — Food Delivery Restaurants (without skill)

> Baseline output for `benchmarks/results/food-delivery-restaurants-2026-12-22-without-skill/`. Direct implementation, no methodology.

## Method

- `scripts/audit_accessibility.py` — 0 errors / 1 warning (unlabeled search input). *(Note: first run crashed on emoji in source — script bug fixed separately.)*
- Browser DOM checks: render, search interaction, overflow.

## Critical Findings

1. **Search and filters do nothing** — zero JavaScript. Typing in search leaves all 5 cards; clicking cuisine chips only changes button color. The task's core requirement ("filters actually work on the mock data") is unmet.
2. **Only 5 of 10+ restaurants** — thin content vs spec's 8–12.
3. **Emoji as restaurant images** — 🍕🍣🍔🌮🍜 glyphs in gray boxes; no visual appetite appeal.
4. **No empty state** — if filters worked, there'd be no zero-result handling (they don't, so moot).
5. **No skeleton loading** — instant static render, no perceived-performance design.

## Other Findings

| Issue | Detail |
|---|---|
| Bottom nav | Emoji icons (🏠📋❤️👤), divs not buttons — not keyboard accessible, no active semantics beyond color |
| Filter chips | Emoji cuisine names; "active" is class-only, no aria-pressed |
| Cards | Not clickable elements — divs, no tap feedback |
| A11y | Search input unlabeled; emoji announced literally; nav items are divs |
| Visual | Orange gradient background (loud, not appetite-warm); emoji-heavy |

## Verdict

**Fail on core requirement.** Discovery without working filters is a list, not a product. Combined with emoji imagery and dead controls, this is the pattern the methodology exists to prevent — though it's more functional failure than aesthetic failure this time.
