# Layout: List / Index Page

## What It Is

A page whose primary content is a collection of items — files, records, articles, products — usually with search, filters, sorting, and pagination.

## When to Use

- Browsing collections: documents, orders, users, posts, products.
- Anywhere the list IS the interface (file managers, admin tables, feeds).

## When NOT to Use

- Collections of <10 items with no management needs — cards or simple stacks suffice.
- When items need rich individual treatment — card grids beat dense lists.

## Anatomy

```
┌────────────────────────────────────────────┐
│ Page title              [+ New Item]       │
├────────────────────────────────────────────┤
│ [Search…]  [Filter ▾]  [Sort ▾]            │
│ Active filters: [Status: Active ✕]         │
├────────────────────────────────────────────┤
│ ☑ │ Item title        │ Status │ Date  ⋯   │ ← header
│ ☐ │ First item        │ ● Act  │ Dec 20   │
│ ☐ │ Second item       │ ○ Pen  │ Dec 19   │
│   ...                                        │
├────────────────────────────────────────────┤
│ Showing 1–20 of 147        < 1 2 3 … 8 >    │
└────────────────────────────────────────────┘
```

### Header

- **Title**: plural noun naming the collection ("Invoices", "Team members").
- **Primary action**: "New item" / "Add" / "Create" — top-right.
- **Count**: total items if meaningful ("147 invoices").

### Toolbar

- **Search**: scoped to the collection.
- **Filters**: common facets exposed; overflow in "More filters".
- **Sort**: current sort visible; options in dropdown.
- **View toggle** (optional): list/grid/table view switcher.

### List Content

Choose representation by data:

| Representation | Best for |
|---|---|
| **Table** | Structured comparable data (see `patterns/data-tables.md`) |
| **List rows** | Mixed content, previews, status (files, messages) |
| **Cards** | Visual items, browsing (products, articles) |
| **Feed** | Chronological streams (activity, notifications) |

### Footer / Pagination

- **Count + range**: "Showing 1–20 of 147".
- **Pagination**: numbered pages for browsable collections; "Load more" for feeds; infinite scroll only where appropriate (see `patterns/search-filtering.md`).

## Behavior Rules

- **URL state**: search, filters, sort, page in query params — shareable, back-button-friendly.
- **Selection**: checkboxes for bulk actions (see `patterns/bulk-actions.md`).
- **Row click → detail**: whole row navigable; inner actions isolated.
- **Empty results**: filtered-empty state with clear-filters action; true-empty state with create action.
- **Loading**: skeleton rows matching real row height.

## Responsive

- **Desktop**: full toolbar, table/list with all columns.
- **Tablet**: toolbar wraps; secondary columns hide.
- **Mobile**: search collapses to icon→expand; filters into bottom sheet; rows transform to cards or simplified rows; pagination → infinite scroll or "Load more".

## Accessibility

- List semantics: `<table>` for tabular, `<ul>`/`<li>` or list roles for item lists.
- Sortable headers as buttons with `aria-sort`.
- Filter state announced on change.
- Pagination keyboard-navigable with current page indicated.
- Bulk selection checkboxes labeled.

## Checklist

- [ ] Title names the collection; primary action present.
- [ ] Search/filter/sort all scoped to the collection.
- [ ] Active filters visible and clearable.
- [ ] URL reflects view state.
- [ ] Representation matches data type.
- [ ] All states: loading skeleton, empty, filtered-empty, error.
- [ ] Mobile toolbar doesn't overwhelm.
- [ ] Pagination approach matches content type.
