# Typography — Data-Dense Interfaces

> For dashboards, tables, analytics, logs, and admin tools where information density is the feature.

## Purpose

Data-dense UIs break normal typography rules: body text gets smaller (12–14px), line-heights tighten, and numbers must align. The goal isn't readability of prose — it's **scannability of structure**: columns that align, numbers that compare, statuses that pop.

## Scale

| Role | Size | Weight | Line-height | Notes |
|---|---|---|---|---|
| Page title | 18–20px | 650 | 1.3 | |
| Section header | 13–14px | 650 | 1.3 | Often uppercase small-caps style |
| Table header | 11–12px | 600 | 1.2 | Uppercase, +0.05em tracking, muted |
| Body/cell | 13px | 400–500 | 1.4 | |
| Secondary/meta | 12px | 400 | 1.4 | Muted color |
| KPI value | 24–28px | 700 | 1.1 | Tabular nums essential |
| Mono (IDs, timestamps) | 12–13px | 400 | 1.4 | `ui-monospace` stack |

Base size is typically **13–14px** (vs 16px for content sites). Don't go below 12px for anything users must read.

## Critical Rules

### 1. Tabular numerals — non-negotiable

Any column of numbers must use `font-variant-numeric: tabular-nums` (or a font with tabular figures by default). Proportional digits make columns jitter and comparisons impossible. Apply to: prices, counts, percentages, dates, durations, IDs.

### 2. Column alignment

- Numeric columns: **right-aligned** (units line up).
- Text columns: left-aligned.
- Status/badge columns: centered or left, consistent.
- Never center-align numeric data.

### 3. Density through spacing, not font shrinking

- Row height: 36–44px for tables (comfortable), 32px for ultra-dense logs.
- Cell padding: 8–12px horizontal, 8–10px vertical.
- When space is tight, reduce padding before reducing font size.

### 4. Hierarchy without size explosion

In dense UI, hierarchy comes from **weight + color**, not size jumps:
- Primary text: ink, weight 500–600.
- Secondary: muted color, weight 400.
- Metadata: smaller + muted + often mono.
- Emphasis: weight 700 or accent color — sparingly.

### 5. Mono for technical values

Use `ui-monospace, "Cascadia Code", Consolas, monospace` for: IDs, hashes, timestamps (ISO), code snippets, API keys, log levels. Mono signals "technical value" and prevents confusion with prose.

## Readability Floors

- Minimum 12px for any readable text (11px only for non-essential labels).
- Line-height ≥1.3 even in dense tables (tighter causes line collisions in wrapped cells).
- Max ~3 type styles per table (header, cell, meta) — more becomes noise.
- Contrast still applies: muted text at 12px needs 4.5:1.

## Dark Mode Density

Dense dark UIs (devtools, monitoring) need adjusted contrast:
- Slightly larger sizes help (dark text reads smaller).
- Borders become more important than shadows for row separation.
- Avoid pure white text on pure black — use off-white (#E6EDF3-ish) to reduce halation.

## Checklist

- [ ] `tabular-nums` on all numeric columns
- [ ] Numeric columns right-aligned
- [ ] No text below 12px that's meant to be read
- [ ] Row height ≥32px; cell padding consistent
- [ ] Mono font for IDs/timestamps/technical values
- [ ] Muted text still meets 4.5:1
- [ ] ≤3 type styles per data view
