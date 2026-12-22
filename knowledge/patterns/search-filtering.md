# Pattern: Search & Filtering

## What It Is

Helping users find specific content within a collection — via query, facets, sorting, or a combination.

## When to Use

- Collections large enough that scanning fails (>~20 items, or items users revisit often).
- Users arrive with a target in mind (find invoice #1042) vs. browse intent.

## When NOT to Use

- Tiny collections — filtering UI costs more than it saves.
- When browsing/discovery is the primary intent (feeds, portfolios) — filters constrain exploration; offer categories instead.

## Anatomy

- **Search input**: visible, placeholder describes scope ("Search transactions…" not "Search").
- **Filters/facets**: category, date range, status — exposed as chips, dropdowns, or a filter panel.
- **Sort control**: separate from filters; shows current sort.
- **Result count**: "24 results" — confirms the query worked.
- **Active filter display**: visible chips/badges for each applied filter with individual remove + "Clear all".

## Search Behavior

- **Debounce** input (~300ms); show loading state for slow queries.
- **Search-as-you-type** for small datasets; explicit submit for server search.
- **Recent searches** and **suggestions** aid discovery.
- **No results**: show the query, offer spelling suggestions, "clear filters" action — never a dead end (see `empty-states.md`).
- **Highlight matches** in results where feasible.

## Filter Design

- **Default filters reflect the common case** — don't hide the default view behind required filtering.
- **Multi-select vs single-select**: match the data model; show counts per option when useful.
- **Date ranges**: presets (Today, 7 days, 30 days, Custom) beat raw date pickers for common cases.
- **Filter state in URL** where applicable — enables sharing, back-button, refresh persistence.

## Sorting

- Default sort matches intent: newest first for temporal data, alphabetical for directories, relevance for search.
- Sort control visible near results header; current sort indicated.
- Secondary sort tiebreakers keep order stable.

## Mobile

- Search icon expands to full-width input; filters move to a bottom sheet or dedicated screen.
- Applied filters visible as a count badge on the filter button.
- Avoid filter panels that cover the results entirely without clear apply/cancel.

## Accessibility

- Search input has a label (visible or `aria-label`).
- Filter changes announced via live region for result count.
- Keyboard: `/` to focus search is a common, documentable shortcut.
- Filter controls are real form elements (selects, checkboxes), not custom divs.

## Checklist

- [ ] Search scope is clear from placeholder/label.
- [ ] Active filters always visible and individually removable.
- [ ] No-results state offers recovery paths.
- [ ] Default sort matches user intent.
- [ ] Result counts shown.
- [ ] Filter state survives refresh/navigation where expected.
- [ ] Mobile filter UI doesn't hide results without clear exit.
