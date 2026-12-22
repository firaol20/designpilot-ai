# Component: Dialog / Modal

## Purpose

A focused overlay that interrupts the current task to demand attention or collect input. Use sparingly — every dialog is a tax on the user's flow.

## When to Use

- Confirming destructive or irreversible actions.
- Collecting required input that can't live inline.
- Displaying critical information the user must acknowledge.
- Short, self-contained tasks (rename, confirm, quick create).

## When NOT to Use

- For non-critical information — use inline messages, toasts, or dedicated pages.
- For complex multi-step flows — use a full page or drawer instead.
- For optional upsells or marketing — never interrupt for promotion.
- When the user needs to reference underlying content — modals block it.

## Anatomy

- **Overlay/scrim**: dims background; click-to-dismiss where safe.
- **Title**: states the purpose as a question or action: "Delete project?" not "Warning".
- **Body**: the minimum explanation needed for the decision.
- **Actions**: max 2–3 buttons; primary action reflects the consequence ("Delete" for destructive, styled as destructive).
- **Close**: X button top-right + Esc key + scrim click (where dismissal is safe).

## Variants

| Type | Use | Dismissal |
|---|---|---|
| **Alert/dialog** | Critical info, confirmations | Explicit action required |
| **Modal form** | Short input collection | Cancel or submit |
| **Drawer/side panel** | Richer content, reference-while-editing | Scrim click, Esc, X |
| **Bottom sheet** | Mobile-appropriate modal alternative | Swipe down, scrim, X |

## States

- **Loading**: async action in progress — disable buttons, show progress, prevent double-submit.
- **Error**: inline within dialog; keep dialog open so user can retry.
- **Success**: close dialog + confirm via toast — don't show success inside a dialog.

## Behavior Rules

- **Focus management**: focus moves into dialog on open (first field or primary action); focus TRAPPED inside while open; focus RETURNS to trigger on close.
- **Scroll**: background scroll locked while open.
- **Stacking**: avoid dialogs on dialogs — if needed, use a different pattern.
- **Size**: fit content; cap height with internal scroll for long content.
- **Destructive confirmations**: state consequence explicitly ("This will permanently delete 47 items").

## Accessibility

- `role="dialog"` or `role="alertdialog"` + `aria-modal="true"`.
- `aria-labelledby` pointing to title; `aria-describedby` for body if needed.
- Esc closes (unless action in progress); Tab cycles within dialog.
- Screen reader announces dialog on open.
- Mobile: bottom sheet pattern preferred over centered modal.

## Platform Notes

- **Web**: centered modal or drawer; scrim click dismisses.
- **iOS**: sheets for tasks, alerts for critical; respect platform modal conventions.
- **Android**: Material dialogs; consider bottom sheets for richer content.
- **Flutter/RN**: `showDialog`/`Modal` widgets; platform-adaptive dialogs preferred.

## Checklist

- [ ] Title states the purpose clearly.
- [ ] Actions are consequence-labeled ("Delete project" not "OK").
- [ ] Focus trapped and restored correctly.
- [ ] Esc/scrim dismissal where safe.
- [ ] Loading prevents double-submit.
- [ ] Errors keep dialog open with inline message.
- [ ] Mobile uses appropriate sheet pattern.
- [ ] Used only when interruption is justified.
