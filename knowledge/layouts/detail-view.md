# Layout: Detail / Record View

## What It Is

A single-entity page showing everything about one record — a user, order, document, or transaction — with actions and related data.

## When to Use

- Drill-down from lists/tables: click a row → detail view.
- Entities too rich for a table row or card.
- The primary workspace for working *on* one thing.

## When NOT to Use

- For scanning/comparing many records — stay in the list with inline expansion.
- For simple entities where a modal or popover suffices.
- When users constantly switch between records — master-detail beats navigation-per-record.

## Anatomy

```
┌────────────────────────────────────────────────┐
│ ← Back    Entity title          [Actions]      │
├────────────────────────────────────────────────┤
│ Tabs: Overview | Activity | Settings | ...     │
├────────────────────────────────────────────────┤
│                                                │
│  Main content area (per tab)                   │
│                                                │
└────────────────────────────────────────────────┘
```

### Header

- **Back link/button**: always present; returns to the list preserving scroll/filters.
- **Title**: entity name/identifier — the primary identifier, not internal IDs.
- **Status badge**: current state (Active, Pending, Failed) near title.
- **Actions**: primary action (Edit, Approve) + overflow menu for secondary/destructive.

### Tabs (when content exceeds one screen)

- Group related information: Overview, Activity/History, Related items, Settings.
- Default tab = Overview (the answer to "what is this?").
- Tab state in URL where possible — deep-linkable.

### Content Sections

- **Key facts first**: the 3–5 attributes users check most, above the fold.
- **Sections with headings**: group related fields; use description lists for label:value pairs.
- **Activity/history**: chronological feed of changes — scannable, timestamped.
- **Related data**: linked entities as cards/chips with navigation.

## Variants

| Variant | Best for |
|---|---|---|
| **Tabbed detail** | Entities with distinct facets (user: profile/activity/settings) |
| **Single scroll** | Simpler entities where everything fits conceptually |
| **Master-detail** | Users frequently compare/switch records (email, tickets) |
| **Side panel** | Quick preview without leaving list context |

## States

- **Loading**: skeleton matching layout (header bar, content blocks).
- **Not found**: "This record doesn't exist or was deleted" + back link — not a generic 404.
- **Error**: retry mechanism; partial render if some sections load.
- **Permission denied**: explain access level; don't show broken/empty sections.
- **Deleted/archived**: banner indicating state; actions adjusted accordingly.

## Responsive

- **Desktop**: max-width container (~960–1200px); tabs horizontal; actions top-right.
- **Tablet**: tabs may wrap or collapse to dropdown.
- **Mobile**: single column; header stacks (title → status → actions); tabs become horizontal scroll or dropdown; back button prominent.

## Accessibility

- Page title = entity name (`<h1>`).
- Tabs use proper tab semantics (role=tablist/tab/tabpanel).
- Status badges have text, not color-only.
- Back link is first in tab order.
- Destructive actions in overflow menu, confirmed.

## Example: Order Detail

```
← Orders    Order #1042 — Acme Corp    [Refund] [⋯]
─────────────────────────────────────────────
Status: ● Fulfilled    Placed: Dec 18    Total: $1,240
─────────────────────────────────────────────
[Items] [Activity] [Notes]
─────────────────────────────────────────────
Item table → quantities, prices, SKUs
```

## Checklist

- [ ] Back navigation preserves list context.
- [ ] Title is human-meaningful identifier.
- [ ] Status visible near title.
- [ ] Primary action prominent; destructive in overflow.
- [ ] Key facts above the fold.
- [ ] Tab state deep-linkable.
- [ ] All load/error/not-found states designed.
- [ ] Mobile header stacks cleanly.
