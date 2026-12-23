# Layout: Grid Systems

## Purpose

Provide structure and consistent spacing so layouts stay aligned, readable, and responsive without per-element guesswork.

## When to Use

- Any multi-column page or app screen.
- When a team ships UI — a shared grid is a shared contract.
- Always, for spacing decisions at component level (soft grid).

## When NOT to Use

- Single-column mobile screens — margins + spacing scale is enough (see below).
- Art-directed marketing pages where deliberate asymmetry IS the design — still use the spacing scale, but column math may not apply.

## Column Grids (Web / Large Screens)

**Default: 12 columns.** Divisible by 2, 3, 4, 6 — maximum layout flexibility. Use 8 when the design is simpler; never use prime-ish counts (5, 7, 11) that can't produce even splits.

**Anatomy:**
- **Columns** — vertical tracks.
- **Gutters** — fixed gaps between columns (typically 16–24px web).
- **Margins** — space outside the grid at screen edges (typically 24–64px+; too-small margins make designs feel cramped).
- **Module** — column × row intersection; the unit you place content into.

**Fluid vs fixed:**
- *Fluid*: column widths scale with viewport, gutters/margins fixed → responsive pages, dashboards, marketing.
- *Fixed*: column widths fixed, outer margins absorb extra space → forms, articles, reading content. Long-form text stretched to 2000px is unreadable; cap measure (~65–75ch) regardless.

**Column width math** (1440px screen, 12 cols, 20px gutters, 160px margins):
```
(1440 − 11×20 − 2×160) / 12 = 75px per column
```

## Soft Spacing Grid (All Platforms)

The 8pt grid for margins/padding/dimensions — but prefer the **soft** variant: measure spacing in scale steps without forcing every element's box onto the grid.

- **Base 8pt** for web/desktop → scale: 8, 16, 24, 32, 40, 48…
- **Base 4pt for mobile** → scale: 4, 8, 12, 16, 20, 24, 28, 32… (denser screens need finer steps)
- If you frequently need a value between steps, the base was too coarse — adjust it.
- Align mixed-size text on the **baseline**, not center.

## Mobile Layout

Skip column grids. Two rules:

1. **Margins = safe space**: 20–24px on each side; never place content inside it.
2. **Space everything from the scale**: 4pt-based steps.

If a mobile screen genuinely needs columns (e.g., stat grids), 2 or 4 columns max.

## Checklist

- [ ] Column count divisible into useful fractions (12/8/6/4).
- [ ] Gutters and margins set deliberately — margins ≥ comfortable reading gap.
- [ ] Fluid grid for app/dashboard UIs; fixed measure for forms and articles.
- [ ] Component spacing uses the soft-grid scale — no arbitrary 13px/17px gaps.
- [ ] Mobile: 20–24px margins, 4pt spacing scale, content never in the margin.
- [ ] Rough wireframe sketched before committing to a grid.
