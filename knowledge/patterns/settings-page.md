# Pattern: Settings / Preferences Page

## What It Is

A structured interface for user preferences, account management, and app configuration. One of the most common pages in any product.

## When to Use

- Any app with user-configurable options, account settings, or admin controls.

## When NOT to Use

- For one-off actions (those belong in context, not settings).
- For content the user needs constantly — settings are visited rarely; don't bury daily controls there.

## Anatomy

Two dominant structures:

### Sidebar navigation (many sections)

```
┌──────────┬─────────────────────────────┐
│ Account  │  [selected section content] │
│ Profile  │                             │
│ Security │                             │
│ Billing  │                             │
│ Notifications                    │
│ Advanced │                             │
└──────────┴─────────────────────────────┘
```

Best for 5+ sections. Sidebar shows all options at once; selected section loads beside it.

### Grouped single page (few sections)

Sections stacked vertically with anchor nav or just scroll:

```
Profile
  [fields]

Notifications
  [toggles]

Privacy
  [toggles]
```

Best for ≤4 sections or mobile.

## Section Design Rules

- **Group by user mental model**, not database schema: "Privacy" not "user_settings_v2".
- **Destructive actions last and separated**: delete account / sign out live at the bottom, visually distinct, with confirmation.
- **Save model**: prefer immediate-apply toggles for simple settings; explicit Save button for multi-field forms (and say what saves when).
- **Defaults matter**: show current values, not placeholders.

## States

- **Saving**: inline indicator near the changed control ("Saving…" → check), not a page-level spinner.
- **Saved**: subtle confirmation; don't over-celebrate routine saves.
- **Error**: inline near the field/control that failed; preserve other changes.
- **Dirty state**: if using explicit save, warn on navigation away from unsaved changes.

## Responsive

- Sidebar → top tabs or accordion on mobile; never horizontal-scroll the nav.
- Full-width inputs on mobile; constrained measure (~640px) on desktop for readability.

## Accessibility

- Settings landmarks: `nav` for section list, `main`/`section` for content.
- Toggles are real checkboxes/switches with labels — not styled divs.
- Focus moves to the section heading when switching sections.
- Destructive actions require typed confirmation or multi-step for irreversible ones.

## Checklist

- [ ] Sections grouped by user mental model.
- [ ] Destructive actions separated, last, and confirmed.
- [ ] Save behavior is predictable and communicated.
- [ ] Every setting shows its current value.
- [ ] Errors appear inline next to the failing control.
- [ ] Mobile navigation pattern chosen deliberately.
