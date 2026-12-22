# Pattern: Empty States

## What It Is

The interface shown when a list, page, or section has no content. Empty states are where most interfaces abandon users — a blank screen communicates nothing.

## When to Use

Every list, table, dashboard section, search result, and collection view needs one. If content can be empty, design the empty state.

## When NOT to Use

- Never show an empty state for a loading condition — that's a loading state.
- Don't show empty states for transient zeros (e.g., "0 results" in a filter that will populate on interaction) unless the zero is the resting state.

## Anatomy

An effective empty state has up to four elements:

1. **Icon or illustration** — communicates the *kind* of emptiness (optional; skip if it adds noise).
2. **Headline** — states the situation plainly: "No projects yet", not "Nothing here".
3. **Explanation** — one sentence on why it's empty or what will appear: "Projects you create will show up here."
4. **Primary action** — the button/link that resolves the emptiness: "Create project".

## Types of Empty States

| Type | Cause | Response |
|---|---|---|
| **First-use** | User hasn't created anything yet | Explain value + primary creation action |
| **Cleared** | User deleted/filtered everything out | Explain + action to restore or adjust filters |
| **No results** | Search/filter found nothing | Show the query, suggest corrections, offer to clear filters |
| **Error-adjacent** | Data failed to load (but that's really an error state) | Error message + retry |

## States and Edge Cases

- **Filtered empty**: always show what filter caused it and a one-click "Clear filters".
- **Permission empty**: content exists but user can't see it — explain access, don't pretend it's empty.
- **Partial empty**: a dashboard where one widget is empty — scope the empty state to that widget, don't blank the page.

## Example

```
┌─────────────────────────────┐
│  [icon]                     │
│  No transactions yet        │
│  Your recent transactions   │
│  will appear here.          │
│                             │
│  [ + Add transaction ]      │
└─────────────────────────────┘
```

Bad: an empty table with headers and no explanation. The user can't tell if it's broken, loading, or genuinely empty.

## Platform Notes

- **Mobile**: empty states fill the screen; center content, keep the action thumb-reachable.
- **Web**: empty states can be inline within a section — match the section's visual weight.
- **Desktop apps**: same rules; toolbars/filters above the empty region must remain usable.

## Checklist

- [ ] Every possible empty region has a designed state.
- [ ] Headline names the situation specifically.
- [ ] A clear action resolves the emptiness.
- [ ] Filtered-empty states offer to clear filters.
- [ ] Empty ≠ loading ≠ error — they're distinct states.
