# Layout: Dashboard

## What It Is

An overview screen aggregating the most important metrics, statuses, and entry points for a product area. The home base of analytics, admin, and monitoring tools.

## When to Use

- Product areas where users need a situational overview before drilling in.
- Roles that monitor many things at once (analytics, finance, ops, admin).

## When NOT to Use

- Single-task products — a dashboard adds navigation overhead for one workflow.
- Content-first products (reading, browsing) — dashboards interrupt flow.
- Mobile-first consumer apps — dense grids don't survive small screens; use progressive disclosure instead.

## Anatomy

```
┌────────────────────────────────────────────────┐
│ Header: title, date range, primary action     │
├──────────┬─────────────────────────────────────┤
│ Sidebar  │ KPI cards row (3–5 key metrics)     │
│ / nav    ├─────────────────────────────────────┤
│          │ Primary chart / main visualization  │
│          ├──────────────────┬──────────────────┤
│          │ Secondary panel  │ Secondary panel  │
│          └──────────────────┴──────────────────┘
└──────────┴─────────────────────────────────────┘
```

### Regions

1. **Header**: page title, context controls (date range, filters, refresh), primary action ("New report", "Add widget").
2. **KPI strip**: 3–5 headline metrics — big number, label, delta vs. comparison period, sparkline optional.
3. **Primary visualization**: the chart/table that answers the main question.
4. **Secondary panels**: supporting data, recent activity, alerts.
5. **Navigation**: sidebar (desktop) or bottom tabs/drawer (mobile) to other areas.

## Hierarchy Rules

- KPIs are scannable in <5 seconds: largest numbers on the page after the title.
- The primary visualization gets the most space — roughly 60–70% of content width.
- Secondary panels support, never compete.
- Real data beats decoration: every widget must answer a question.

## Grid and Spacing

- 12-column grid (desktop); consistent gutters (16–24px).
- Cards/panels share the same padding, radius, and shadow tokens.
- KPI cards align to the same row height; content vertically centered.
- Whitespace between panels ≥ internal padding — sections must read as separate.

## Widget States (critical — dashboards have many async panels)

Each panel independently needs:

- **Loading**: skeleton matching final layout (not a spinner).
- **Empty**: "No data for this period" + what would populate it.
- **Error**: panel-scoped error with retry — one failed widget must not blank the dashboard.
- **Partial**: some data missing — indicate clearly, don't silently show incomplete charts.

## Responsive Behavior

- **Desktop (>1280px)**: full grid, sidebar visible.
- **Tablet (~768–1280px)**: sidebar collapses to icons/drawer; grid reflows to 2 columns.
- **Mobile (<768px)**: single column stack — KPIs become horizontal scroll cards or 2×2 grid; charts simplify (fewer series, touch-friendly); secondary panels move below or behind tabs.

Mobile dashboards should prioritize: top 2–3 KPIs + primary chart. Everything else is progressive disclosure.

## Customization (advanced)

If users can rearrange widgets:

- Drag handles clearly visible; keyboard-accessible reordering.
- Reset-to-default option.
- Persist layout per user.
- Don't allow layouts that break hierarchy (tiny primary chart, huge secondary panel).

## Accessibility

- Charts need text alternatives: data tables or summaries for screen readers.
- KPI deltas announced with context ("up 12% vs last month").
- Color is never the sole signal for trends — pair with arrows/labels.
- Auto-refreshing dashboards need pause control.

## Checklist

- [ ] 3–5 KPIs max in the strip; each answers a question.
- [ ] Primary visualization dominates the layout.
- [ ] Every panel has loading/empty/error states.
- [ ] One panel's failure doesn't break the page.
- [ ] Mobile shows prioritized subset, not shrunk desktop.
- [ ] Charts have non-visual alternatives.
- [ ] Filters/controls affect all relevant panels consistently.
