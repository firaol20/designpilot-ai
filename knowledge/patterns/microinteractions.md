# Pattern: Microinteractions & Feedback Motion

## Purpose

Small animated responses to user actions that confirm "the interface heard me" — the difference between usable and delightful.

## When to Use

- Every meaningful user action deserves feedback: toggles, likes, adds, sends, selections.
- State changes that happen fast enough to go unnoticed without motion (a checkmark appearing, a heart filling).
- Loading: spinners/skeletons are microinteractions too — they communicate "working, wait".

## When NOT to Use

- Decorative animation that doesn't respond to the user — that's ornament, not feedback.
- Long choreographed sequences on critical paths — they delay the user's goal.
- Heavy 3D/blitter effects that tank performance on low-end devices.

## Rules

- **Purpose first**: a microinteraction exists to show a state change or confirm an action — if removing it loses nothing, it probably shouldn't exist.
- **Fast**: aim ≤300ms for most UI feedback; hard ceiling ~1000ms. Users act quickly — don't make them wait for beauty.
- **Eased, not linear**: `ease-out` for elements entering/appearing (fast start, gentle settle — like a braking car), `ease-in` for exits, `ease-in-out` for on-screen moves. Linear motion feels mechanical and unnatural.
- **Subtle state changes beat big animations**: a heart scaling 1→1.15→1 with a color fill communicates more than a 2-second confetti show.
- **Never lengthen an animation just to show it off** — the content is the star; motion is the supporting cast.
- **Honor `prefers-reduced-motion`** — provide instant state changes (or minimal fades) for users who need it.
- **Feedback must be perceivable**: if the change is invisible (same color, 2px move), the interaction failed — strengthen the signal, don't add more animation.

## Common Patterns

| Action | Feedback |
|---|---|
| Toggle/switch | Knob slides + track color change (~200ms) |
| Like/favorite | Icon fills + subtle scale bounce |
| Tab selection | Indicator slides to active tab |
| Add to cart | Button morphs to check / badge increments |
| Form submit | Button → spinner → success state |
| Delete | Item collapses/fades + undo toast |
| Pull-to-refresh | Spinner reveals under threshold |

## Checklist

- [ ] Every primary action produces visible feedback within ~100ms.
- [ ] Durations ≤300ms typical, ≤1000ms max.
- [ ] Easing used — no linear UI motion.
- [ ] `prefers-reduced-motion` respected.
- [ ] No animation blocks or delays task completion.
- [ ] State changes are perceivable without animation too (color/shape/icon also change).
