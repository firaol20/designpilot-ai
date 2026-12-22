# Example: Steady Habit Detail — SwiftUI (native iOS)

The "Steady" habit tracker's detail screen written in **SwiftUI** — the platform-native counterpart to `examples/mobile/habit-tracker/` (which is a mobile-web emulation). Same product, same calm-instrument thesis, expressed in iOS idioms per `skills/designpilot/platforms/ios.md`.

## Files

- `HabitDetailView.swift` — complete view (~130 lines), iOS 17+, includes `#Preview`
- `design-brief.md` — Define stage output
- `design-system.md` — Direct stage output (web→native token mapping)
- `audit-report.md` — Verify stage output

## What This Demonstrates

- **iOS HIG conventions**: large-title navigation, grouped inset `List`, system background, semantic colors
- **Native accessibility**: combined accessibility element on the progress ring, per-item labels, `role: .destructive`
- **Dynamic Type + Reduce Motion**: semantic fonts throughout, spring animation gated on `accessibilityReduceMotion`
- **The skill's platform guide applied**: `platforms/ios.md` says prefer system components and semantic colors over custom styling — this file is that rule made concrete

## Try It

Requires macOS + Xcode:

1. Create a new SwiftUI project (iOS 17+)
2. Drop `HabitDetailView.swift` into the project
3. `#Preview` renders it instantly — or push it inside a `NavigationStack`

## Verification Status

⚠️ **Not compiled** — this environment is Windows with no Xcode toolchain. The code follows documented SwiftUI APIs (iOS 17) but has not been build-verified. See `audit-report.md` for the honest verification record.
