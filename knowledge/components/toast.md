# Component: Toast / Snackbar

## Purpose

Brief, non-blocking notification confirming an action or reporting a minor event. See `patterns/notifications.md` for when toasts are the right channel.

## When to Use

- Action confirmations: "Saved", "Link copied", "Item deleted".
- Undo opportunities: "Item deleted — Undo".
- Non-critical background events: "Sync complete".

## When NOT to Use

- Errors requiring user action — use inline errors or dialogs.
- Critical information — never auto-dismiss.
- Anything needing >~8 seconds to read or act on.
- Marketing/promotions — toasts are for system feedback, not advertising.

## Anatomy

- **Message**: concise outcome — "3 items deleted".
- **Action** (optional): single verb — "Undo", "View".
- **Dismiss**: X or auto-dismiss after duration.
- **Icon** (optional): severity/type indicator.

## Variants

| Variant | Use | Visual |
|---|---|---|
| **Neutral/info** | Confirmations, status | Default surface color |
| **Success** | Completed actions | Subtle success accent |
| **Warning** | Caution, non-blocking issues | Warning accent |
| **Error** | Failed actions user should know | Error accent — but consider if a toast is enough |

Keep variants subtle — a toast is feedback, not an alarm.

## Behavior

- **Duration**: 3–5s simple confirmations; longer (or sticky) when an action is offered.
- **Position**: consistent placement — bottom-center (web), bottom (mobile). Never top-center where it collides with headers.
- **Stacking**: newest bottom or top consistent; cap ~3 visible; oldest dismisses first.
- **Hover pause**: hovering a toast pauses its timer — users can't lose an action mid-reach.
- **Action click**: executes and dismisses.
- **Queue**: rapid-fire actions shouldn't spam — deduplicate identical messages ("Saved" ×5 → one toast).

## Accessibility

- `role="status"` with `aria-live="polite"` — announced without stealing focus.
- Actionable toasts need keyboard access: they're in tab order or announced with instructions.
- Don't move focus to the toast.
- Color never sole signal — icon/text carries meaning.

## Platform Notes

- **Web**: bottom-center or bottom-right; max-width ~400px; slide-up entrance.
- **iOS**: minimal transient feedback; often in-app banners or subtle confirmations.
- **Android**: Material Snackbar — bottom, optional action, 4–10s duration, swipe-to-dismiss.
- **Flutter/RN**: `SnackBar` (Material) or platform-equivalent; keep duration short.

## Anti-Patterns

- Toast for every save — once is enough; routine saves can be silent.
- "OK"-style toasts with no information.
- Multiple stacked toasts covering the screen.
- Auto-dismissing error toasts that contained the only error message.
- Toasts as the sole feedback for critical failures.

## Checklist

- [ ] Message states outcome concisely.
- [ ] Duration appropriate (shorter = less important).
- [ ] Optional action is a single clear verb.
- [ ] Position consistent across the app.
- [ ] Hover/focus pauses dismissal.
- [ ] Identical messages deduplicated.
- [ ] Announced politely to screen readers.
- [ ] Never used for critical/blocking information.
