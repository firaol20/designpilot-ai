# Pattern: Command Palette

## What It Is

A keyboard-first search/command overlay (Cmd/Ctrl+K style) that lets users find content, run actions, or navigate without touching a mouse.

## When to Use

- Apps with many destinations, actions, or records (dashboards, editors, admin tools).
- Power users who benefit from keyboard speed.
- As a complement to visible navigation — not a replacement for discoverability.

## When NOT to Use

- Simple apps with few features — the palette adds complexity without payoff.
- Mobile-primary interfaces — hardware keyboards are rare; touch users need visible UI.
- As the *only* way to reach features — everything in the palette must also exist in visible navigation.

## Anatomy

- **Trigger**: visible search affordance in header/nav + keyboard shortcut (⌘K / Ctrl+K).
- **Input**: autofocused text field with placeholder hinting scope ("Search or type a command…").
- **Results**: grouped list — Actions, Navigation, Recent items, Content matches.
- **Footer hints**: keyboard shortcuts (↑↓ navigate, ↵ select, esc close).
- **Empty result**: "No results for 'x'" + suggestions.

## Behavior

- Fuzzy matching on labels; recent items boost relevance.
- Arrow keys move selection; Enter executes; Esc closes.
- Selecting a result closes the palette and navigates/acts.
- Recently used commands surface first.

## States

- **Loading**: results-as-you-type with debounce; skeleton or spinner for async search.
- **No results**: helpful message, not a dead end.
- **Error**: search backend failure — degrade to local filtering if possible.

## Accessibility

- `role="dialog"` or `role="combobox"` + `aria-activedescendant` pattern.
- Focus trapped while open; focus returns to trigger on close.
- Announce result count changes via live region.
- Full keyboard operation is the point — test it thoroughly.

## Example

```
┌──────────────────────────────────────┐
│ 🔍 Search or type a command...       │
├──────────────────────────────────────┤
│ Recent                               │
│  › Invoice #1042                     │
│  › Settings                          │
│ Actions                              │
│  › Create new project                │
│  › Toggle dark mode                  │
│ Navigation                           │
│  › Dashboard  Analytics  Team        │
├──────────────────────────────────────┤
│ ↑↓ navigate  ↵ select  esc close     │
└──────────────────────────────────────┘
```

## Checklist

- [ ] Trigger is visible AND keyboard-accessible.
- [ ] Results grouped by type with clear labels.
- [ ] Keyboard fully operable with visible selection.
- [ ] Focus management correct (trap + restore).
- [ ] Everything reachable via palette also reachable via UI.
- [ ] Mobile alternative exists (search icon → same results screen).
