# Pattern: Data Tables

## What It Is

Dense tabular data display with sorting, filtering, pagination, and row actions. The workhorse of dashboards, admin panels, and data-heavy apps.

## When to Use

- Comparing records across the same attributes.
- Users need to scan, sort, or act on many rows.
- Data is structured (columns mean the same thing for every row).

## When NOT to Use

- Fewer than ~5 items with no comparison need — a card list is friendlier.
- Highly heterogeneous content — tables punish irregular data.
- Mobile-primary interfaces where horizontal scrolling is hostile — transform to cards.

## Anatomy

- **Header row**: column labels; sortable columns show direction indicators.
- **Rows**: consistent height where possible; key identifier visually anchored (left, often bold or primary text).
- **Row actions**: overflow menu (⋯) for secondary actions; primary action may be inline.
- **Selection**: checkboxes for bulk actions; highlight selected rows distinctly.
- **Pagination/footer**: row count, page controls, or "Load more".

## States

- **Loading**: skeleton rows matching real row height — never a spinner over a table.
- **Empty**: see `empty-states.md` — "No transactions match your filters" + clear action.
- **Error**: inline error with retry, preserving any applied filters.
- **Partial data**: indicate truncated/partial datasets explicitly.

## Sorting and Filtering

- Sortable columns: click header toggles asc/desc/none; show indicator on active column only.
- Default sort should match user expectation (newest first for transactions, alphabetical for directories).
- Filters: show active filter state visibly; always offer reset.
- Search within table: distinguish table-scoped search from global search.

## Responsive Behavior

Tables don't shrink gracefully — plan the transformation:

- **Priority columns**: hide low-priority columns progressively (`display: none` at breakpoints or column priority config).
- **Card transformation**: each row becomes a card on narrow screens, key fields promoted, rest in expandable detail.
- **Horizontal scroll**: last resort — keep identifier column sticky.

## Accessibility

- Real `<table>` semantics with `<th scope>` — or ARIA grid pattern if custom.
- Sortable headers are buttons with `aria-sort`.
- Row actions keyboard-reachable; overflow menus operable by keyboard.
- Don't rely on color alone for row status — pair with text or icon.

## Example: Transaction Table

| Date | Description | Category | Amount |
|---|---|---|---|
| Dec 20 | Whole Foods | Groceries | −$84.20 |
| Dec 19 | Salary | Income | +$3,200.00 |

- Amount column right-aligned, tabular numerals, color only as reinforcement (green/red) not sole signal.
- Row click → detail view; hover reveals quick actions.
- Mobile: each row → card with date + description + amount, category as chip.

## Checklist

- [ ] Identifier column anchored and scannable.
- [ ] Numeric columns right-aligned with tabular figures.
- [ ] All states designed (loading skeleton, empty, error).
- [ ] Mobile strategy defined (hide columns vs card transform).
- [ ] Sorting/filtering state is visible and resettable.
- [ ] Keyboard and screen-reader paths work.
