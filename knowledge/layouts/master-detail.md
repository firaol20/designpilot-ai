# Layout: Master-Detail

## What It Is

A two-pane layout where the left/top pane lists items and the right/bottom pane shows the selected item's detail — both visible simultaneously.

## When to Use

- Users frequently switch between items while keeping list context (email clients, ticket queues, file browsers, chat apps).
- Comparing items side-by-side matters.
- The list is the navigation; detail is the workspace.

## When NOT to Use

- Detail views need full width (complex editors, dashboards) — use separate pages.
- Lists are tiny — a single page suffices.
- Mobile portrait — two panes don't fit; use list → detail navigation instead.

## Anatomy

```
Desktop:
┌─────────────┬───────────────────────────┐
│ List pane   │ Detail pane               │
│ (320–400px) │ (flexible)                │
│             │                           │
│ ▸ Item A    │  [selected item content]  │
│ ▸ Item B    │                           │
│ ▸ Item C    │                           │
└─────────────┴───────────────────────────┘

Mobile:
List screen → tap → Detail screen (with back)
```

### List Pane

- Scrollable collection; selected item highlighted.
- Each row: identifier/title + key metadata (date, status, preview snippet).
- Search/filter at top of pane.
- Pagination or infinite scroll for long lists.

### Detail Pane

- Full content of selected item.
- Empty state when nothing selected: "Select an item to view details" with illustration/instructions.
- Detail actions contextual to selection.

## Behavior Rules

- **Selection syncs**: clicking a list item updates detail pane instantly.
- **URL reflects state**: `/items/123` deep-links to item 123 selected — back button works.
- **Preserve list scroll/filters**: returning from detail doesn't reset the list.
- **Keyboard**: up/down arrows move selection in list; Enter opens; focus management between panes.
- **Responsive breakpoint**: below ~768–900px, collapse to list→detail navigation (never squeeze two panes).

## Variants

| Variant | Best for |
|---|---|
| **Fixed list + flexible detail** | Most cases — list width stable |
| **Resizable panes** | Power users, complex workflows |
| **Three-pane** | List → detail → sub-detail (file managers, mail with preview) |
| **Overlay detail** | Quick preview without losing list (drawer over list) |

## States

- **No selection**: detail pane shows helpful empty state, not blank.
- **Loading detail**: skeleton in detail pane only — list stays interactive.
- **Deleted item**: if selected item disappears, auto-advance to next or show "item removed".
- **List empty**: empty state spans appropriately; detail pane may hide or show guidance.

## Accessibility

- List uses `listbox`/`option` semantics or grid pattern.
- `aria-selected` on active item; detail pane labelled by selection.
- Focus order: list → detail actions.
- Screen reader announces selection changes.
- Mobile pattern preserves equivalent navigation.

## Example: Email Client

- Left: folder list + message list (sender, subject, snippet, unread state).
- Right: message content, attachments, reply actions.
- Unread items bold; selecting marks read.
- Mobile: inbox list → message view → back to inbox.

## Checklist

- [ ] Selection always visible in list.
- [ ] Detail pane has designed empty state.
- [ ] URL/state sync enables deep-linking.
- [ ] List context preserved across selection changes.
- [ ] Breakpoint collapses to single-pane navigation.
- [ ] Keyboard navigation between panes works.
- [ ] Detail loading doesn't block list interaction.
