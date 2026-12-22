# Interaction & Motion

How interfaces behave: feedback, animation, transitions, gestures, and perceived performance. Load this file when designing or reviewing interactive behavior.

## 1. Why Motion Exists

Motion in UI serves communication, not decoration:

- **Spatial consistency** — showing where elements came from and went (navigation, lists).
- **State change** — confirming an action happened (button press, toggle, toast).
- **Attention** — directing focus to what changed.
- **Continuity** — helping users track content across layout changes.

If an animation doesn't communicate one of these, it is probably decoration — and decoration slows users down.

## 2. Duration Principles

- **Micro-interactions** (hover, press, toggle): 100–200ms. Faster feels instant; slower feels laggy.
- **Transitions** (panel slide, expand/collapse): 200–300ms.
- **Page/major transitions**: 300–500ms maximum.
- Frequent actions get shorter durations; rare dramatic moments can be longer.
- Never make users wait for animation — motion must never block interaction.

## 3. Easing

- **Ease-out** for elements entering (decelerating feels responsive).
- **Ease-in** for elements leaving.
- **Ease-in-out** for on-screen movement.
- Avoid linear easing for UI motion — it feels mechanical.
- Slightly springy/eased curves feel modern; bouncy springs only for playful products.

## 4. Interaction Patterns

- **Immediate feedback**: pressed states, ripples, checkmarks should acknowledge input within ~100ms.
- **Optimistic UI**: reflect the expected result immediately, reconcile after — for reversible actions.
- **Skeleton screens** over spinners for content loading; spinners only for indeterminate waits.
- **Progressive disclosure**: reveal complexity on demand (accordions, menus, step wizards).
- **Undo over confirm** for reversible destructive actions.

## 5. Micro-interactions

Well-crafted micro-interactions have four parts:

1. **Trigger** — what initiates it (hover, click, scroll).
2. **Rules** — what happens.
3. **Feedback** — what the user sees/feels.
4. **Loops/modes** — repetition and end states.

Examples: like-button particle burst, pull-to-refresh, toggle slide, form field focus glow, copy-to-clipboard confirmation.

## 6. Gestures

- Gestures are accelerators, not requirements — every gesture needs a visible control alternative.
- Follow platform conventions: swipe-back on iOS, pull-to-refresh on mobile, drag-and-drop on desktop.
- Provide visual affordances for discoverable gestures where possible.
- Never rely on undocumented or non-standard gestures.

## 7. Reduced Motion and Accessibility

- Respect `prefers-reduced-motion`: replace large movement with fades or instant transitions.
- Never flash content (seizure risk); avoid parallax that causes disorientation.
- Auto-playing motion needs pause/stop controls.
- Vestibular safety: avoid full-screen zooms, rapid zoom/pan, and background parallax by default.

## 8. Performance

- Animate `transform` and `opacity` only — animating layout properties (width, top, margin) causes jank.
- Keep animations on the compositor; avoid animating blur, shadows, or filters on large areas.
- 60fps is the target; dropped frames read as cheapness.

## 9. Motion Checklist

- [ ] Every animation communicates a state change or spatial relationship.
- [ ] Durations are appropriate to frequency (100–300ms typical).
- [ ] Easing matches the element's motion (ease-out entering, ease-in leaving).
- [ ] Interaction is never blocked by animation.
- [ ] `prefers-reduced-motion` is respected.
- [ ] Only transform/opacity are animated for smoothness.
- [ ] Gestures have non-gesture alternatives.
