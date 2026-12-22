# Pattern: Notifications & Feedback

## What It Is

The system for telling users what happened, what needs attention, and what's new — without demanding their focus.

## The Hierarchy of Interruption

Choose the least intrusive channel that works:

| Channel | Interrupts? | Use for | Duration |
|---|---|---|---|
| **Inline message** | No | Field errors, section status | Persistent until resolved |
| **Toast/snackbar** | Briefly | Action confirmations, non-critical updates | 3–8s, dismissible |
| **Banner** | Persistent | System-wide notices, maintenance, policy changes | Until dismissed/resolved |
| **Badge/dot** | No | Unread counts, attention indicators | Until visited |
| **Dialog/alert** | Yes | Critical decisions, errors blocking progress | Until acted on |
| **Push/email** | External | Time-sensitive events user isn't watching for | N/A |

**Rule**: if it can be a toast, don't make it a dialog. If it must persist, don't make it a toast.

## Toast / Snackbar Rules

- **Content**: outcome + optional action — "Project deleted" + "Undo".
- **Position**: bottom-center (web), bottom (mobile apps) — consistent, out of the way.
- **Duration**: ~5s for simple confirmations; longer or persistent if there's an action to take.
- **Stacking**: max 3 visible; newest replaces oldest or queues.
- **Accessibility**: `role="status"`/`aria-live="polite"` for confirmations; don't steal focus.
- **Never**: put critical errors or required actions in auto-dismissing toasts.

## Badges and Dots

- Show **counts** when the number matters (3 unread messages), **dots** when it doesn't (something new).
- Clear on visit — badges that don't clear train users to ignore them.
- Cap display: "99+" not "1,247".

## Notification Centers

For apps with ongoing notifications:

- Group by type or time; mark-all-read action.
- Unread state visually distinct but not garish.
- Deep-link each notification to its subject.
- Empty state: "You're all caught up" — a positive moment, design it.

## Error Communication

- **Field errors**: inline, next to the field, on blur/submit.
- **Form-level errors**: summary at top + links to fields, for multi-error submits.
- **System errors**: page-level error boundary with retry; preserve user input where possible.
- **Silent failures are bugs**: every failed action needs visible feedback.

## Anti-Patterns

- Toast spam: multiple simultaneous toasts for one action.
- "Success!" modals for routine saves — a toast suffices.
- Notifications that can't be disabled for non-essential noise.
- Badge counts on things users can't act on.
- Using red/error styling for neutral information.

## Checklist

- [ ] Each notification type uses the least intrusive viable channel.
- [ ] Toasts have outcomes, optional actions, sane durations.
- [ ] Badges clear when the underlying content is seen.
- [ ] Critical information never auto-dismisses.
- [ ] All async actions produce visible feedback.
- [ ] Screen readers announce status changes appropriately.
