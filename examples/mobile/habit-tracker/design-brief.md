# Design Brief — Steady Habit Tracker (Mobile)

## Objective

Design the home screen of "Steady", a habit-tracking iOS/Android app. Shows today's habits with check-off interaction, streak counts, weekly progress, and gentle encouragement — deliberately avoiding streak-anxiety dark patterns.

## Users

- **Primary user:** Adult building small daily routines (meditation, reading, stretching, no-phone mornings).
- **Context:** Opens app 1–2× daily, mornings/evenings, one-handed, often tired — low cognitive budget.
- **User goal:** Check off today's habits in <10 seconds; feel quietly encouraged, not judged.

## Primary Goal

Make daily check-off frictionless and emotionally safe. The app should feel calm and trustworthy, not like a productivity grind.

## Scope

**In scope:** Greeting + date, habit cards with check-off (working toggle), streak display, weekly progress ring/bar, "today's focus" highlight, bottom tab bar (Today/Stats/Settings), completed-state celebration (subtle).

**Out of scope:** Habit creation flow, stats detail page, notifications, onboarding, accounts.

## Key Interactions

| Action | Trigger | Feedback |
|---|---|---|
| Complete habit | Tap circle/check | Satisfying fill + haptic-style scale, card dims slightly |
| Undo | Tap completed habit | Returns to pending state |
| Switch tabs | Bottom nav tap | Visual active state (screens are mock) |
| View week | Weekly strip | Shows per-day completion dots |

## Information Priority

1. Today's habits (the task list)
2. Progress so far today (ring/bar)
3. Streaks (motivation, secondary)
4. Weekly context (pattern awareness)

## Constraints

- Mobile-first, ~390px; iOS/Android-appropriate (not web conventions).
- 44pt minimum touch targets; safe-area insets.
- Single-file HTML/CSS/JS; SVG icons only — no emoji.
- Calm aesthetic: no red urgency, no streak-loss warnings, no confetti.

## Success Criteria

- [ ] Check-off works and feels satisfying within platform norms
- [ ] Completed vs pending states unmistakable at a glance
- [ ] Streaks shown without anxiety-inducing framing
- [ ] Bottom tabs meet platform conventions
- [ ] No horizontal overflow; readable at arm's length
- [ ] AA contrast; VoiceOver-friendly labels; reduced-motion respected
- [ ] Distinctive calm identity — not another green productivity template

## Assumptions

- 4 habits for today: 2 done, 2 pending at load.
- Streak counts are plausible (3–21 days).
- App name "Steady" and soft sage/cream palette direction.
