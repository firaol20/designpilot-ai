# Pattern: Bulk Selection & Actions

## What It Is

Selecting multiple items in a list/table to apply actions to all of them — the foundation of admin panels, email clients, and data tools.

## When to Use

- Lists/tables where users routinely act on multiple items (delete, archive, export, tag).
- Collections exceeding ~10 items where one-by-one action is tedious.

## When NOT to Use

- Small collections where per-item actions are fast enough.
- When bulk actions are destructive without safeguards — bulk delete needs extra confirmation.

## Anatomy

- **Select-all checkbox**: in header row; tri-state (none/some/all) — "some" shows indeterminate state.
- **Row checkboxes**: one per row; selected rows visually highlighted.
- **Bulk action bar**: appears on selection — replaces or overlays the normal toolbar showing count + actions.
- **Count display**: "3 selected" — always visible while selection active.

## Bulk Action Bar Design

```
┌──────────────────────────────────────────────┐
│ ☑ 3 selected   [Archive] [Tag ▾] [Delete] ✕ │
└──────────────────────────────────────────────┘
```

- **Contextual**: actions relevant to selected item types only.
- **Destructive separated**: delete-style actions visually distinct.
- **Dismiss**: ✕ or Esc clears selection without acting.
- **Persistent while selecting**: stays visible as selection changes.

## Behavior Rules

- **Selection scope**: "select all" selects visible items; if filtered, clarify scope ("All 47 in view" vs "All 1,204 matching filter").
- **Shift-click range select**: standard table behavior, expected by power users.
- **Sticky selection**: selections persist across pagination/filter changes where feasible, or warn when cleared.
- **Destructive bulk actions**: confirmation showing count + impact ("Delete 47 items? This can't be undone").
- **Undo preferred**: for reversible bulk actions, toast with Undo beats confirmation dialogs.

## States

- **No selection**: normal toolbar, no checkboxes emphasized.
- **Selecting**: action bar slides in; row checkboxes active.
- **Partial select-all**: indeterminate checkbox state.
- **Action in progress**: progress indicator; prevent duplicate submission.
- **Action complete**: toast confirmation; selection clears; rows update.

## Accessibility

- Checkboxes are real inputs with labels ("Select row", "Select all").
- `aria-live` announces selection count changes.
- Bulk action bar keyboard-reachable; Esc clears selection.
- Indeterminate state via `aria-checked="mixed"`.

## Mobile

- Long-press enters selection mode; checkboxes appear.
- Bulk action bar bottom-anchored for thumb reach.
- Swipe actions complement but don't replace bulk selection.

## Anti-Patterns

- Select-all that silently selects only the current page when users expect all results.
- Bulk delete without count confirmation.
- Selection lost on every filter change with no warning.
- Checkboxes that look like radio buttons (single-select only).

## Checklist

- [ ] Tri-state select-all with correct semantics.
- [ ] Bulk bar shows count + contextual actions.
- [ ] Destructive actions confirmed with count.
- [ ] Selection scope is explicit when filtered/paginated.
- [ ] Esc/✕ clears selection.
- [ ] Indeterminate state implemented.
- [ ] Mobile has long-press selection mode.
- [ ] Screen readers announce selection changes.
