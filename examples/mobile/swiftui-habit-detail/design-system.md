# Design System — Steady Habit Detail (SwiftUI)

## Design Thesis

Same product ("Steady" — calm habit tracker) as the HTML mobile example, translated to native idioms. The thesis "calm instrument, not engagement machine" maps onto iOS conventions rather than fighting them: system grouped background, semantic colors, native controls. Where the web version used custom calm-green accents, the native version uses **system green for success states only** — because on iOS, users already read green as "good/complete" and gray as "not yet".

## Mapping: web example → SwiftUI

| Web (HTML) | SwiftUI |
|---|---|
| CSS progress ring | `Circle().trim()` + `StrokeStyle(lineCap: .round)` |
| Habit cards list | `List` + `Section` (grouped inset) |
| Week strip | `HStack` of `VStack`s in a `Section` |
| Bottom tab bar | `TabView` (not in this file — parent concern) |
| Calm green `#2E7D5B` | `.green` / `.orange` semantic — system adapts to Dark Mode |
| Custom shadows | None — iOS uses materials/separators, not shadows |

## Key Decisions

- **No custom colors.** `.green` (done/active), `.orange` (paused), `.secondary` (inactive), `.systemGroupedBackground` (canvas). This is deliberate: semantic colors inherit Dark Mode, Increase Contrast, and user tint preferences for free.
- **Semantic fonts only** — `.headline`, `.subheadline`, `.footnote`, `.caption`, `.title` with `.rounded` design for the streak numeral. Dynamic Type scales everything.
- **`.monospacedDigit()`** on the streak number — prevents layout jitter as digits change.
- **Accessibility:** ring is a single combined element with a spoken label ("Current streak: 12 days"); week items get individual labels; reminder footer explains the gentle-nudge philosophy.
- **Reduce Motion:** ring spring animation disabled via `@Environment(\.accessibilityReduceMotion)`.
- **Destructive pattern:** `Button(role: .destructive)` in its own section — system handles confirmation styling.

## What This Example Does NOT Do

- No `NavigationStack` wrapper in the file itself (parent provides it; `#Preview` includes one).
- No haptics, no `sensoryFeedback` — could add `.sensoryFeedback(.success, trigger:)` on check-off in a fuller app.
- No charts — Swift Charts would be the native choice for weekly trends.
