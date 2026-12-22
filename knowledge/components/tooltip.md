# Component: Tooltip / Popover

## Purpose

Small floating hints or lightweight interactive content anchored to a trigger — explanations, shortcuts, quick actions.

## When to Use

- **Tooltip**: brief label/hint on hover or focus (icon-only buttons, truncated text).
- **Popover**: richer content — small forms, menus, previews — anchored to a trigger.

## When NOT to Use

- **Never for essential information**: anything required to use the UI must be visible without hover — tooltips are invisible to touch users and often skipped by desktop users.
- Not for long content — tooltips are single-line hints; popovers cap at small amounts.
- Not for critical errors or confirmations — use dialogs.

## Anatomy — Tooltip

- **Trigger**: icon button, truncated text, or info icon.
- **Bubble**: short text (1 line ideal, max ~2), positioned near trigger.
- **Arrow** (optional): points to trigger.
- **Delay**: ~300–500ms hover intent before showing — prevents flicker.

## Anatomy — Popover

- **Trigger**: button or interactive element.
- **Panel**: titled content area, optional actions.
- **Dismissal**: outside click, Esc, trigger toggle.
- **Arrow/anchor**: visual connection to trigger.

## Behavior Rules

- **Hover + focus**: show on hover AND keyboard focus — never hover-only.
- **Touch**: tap toggles on touch devices (no hover); ensure an equivalent path exists.
- **Positioning**: prefer below trigger; flip when near viewport edge; never clip.
- **Dismissal**: Esc closes; outside click closes popovers; tooltips dismiss on scroll/leave.
- **Delay**: intentional delay prevents accidental triggers; focus shows immediately for keyboard users.
- **No nested tooltips**: one at a time.

## States

- **Hidden / visible**: animated subtly (fade/scale ~150ms) — no bouncy motion.
- **Positioned**: collision-aware placement.
- **Interactive popover**: stays open while interacting inside; tooltip closes on leave.

## Accessibility

- **Tooltip**: `role="tooltip"` + `aria-describedby` on trigger for essential hints; for redundant labels prefer `aria-label`.
- **Popover**: `role="dialog"` (non-modal) or appropriate menu semantics; focus management for interactive content.
- Keyboard: Esc dismisses; Tab moves into interactive popovers.
- Touch users get tap-triggered tooltips — verify content is reachable.

## Platform Notes

- **Web**: custom or library tooltips; long-press on mobile for touch.
- **iOS**: limited tooltip conventions — prefer visible labels; info buttons open popovers/sheets.
- **Android**: long-press tooltips; popovers via menus.
- **Flutter/RN**: `Tooltip` widgets exist; keep hints brief.

## Anti-Patterns

- Tooltip containing essential instructions ("Click here to…").
- Tooltip on every icon — clutter; label the icon instead.
- Tooltip that can't be dismissed or follows scroll awkwardly.
- Popover used for what should be a dialog (needs modality).
- Tiny touch targets for tooltip triggers on mobile.

## Checklist

- [ ] Content is hint-level, not essential.
- [ ] Shows on hover AND focus.
- [ ] Touch-accessible equivalent exists.
- [ ] Position collision-aware.
- [ ] Esc/outside-click dismissal for popovers.
- [ ] Correct ARIA (`tooltip`/`dialog` roles).
- [ ] Not overused — visible labels preferred.
