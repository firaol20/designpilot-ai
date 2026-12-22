# Design Brief — Steady Habit Detail (SwiftUI)

> Native iOS worked example — complements `examples/mobile/habit-tracker/` (HTML mobile) with platform-native conventions per `platforms/ios.md`.

## Objective

Habit detail screen for "Steady": streak visualization, weekly completion, stats, reminder settings, archive action.

## Users

- **Primary user:** Habit-tracker user reviewing progress — daily/weekly check-ins.
- **Context:** iPhone, one-handed use, Dynamic Type may be enlarged.
- **User goal:** See streak at a glance, review the week, adjust reminder.

## Scope

**In scope:** Single `HabitDetailView.swift` — SwiftUI, iOS 17+, List-based grouped layout, `#Preview`.

**Out of scope:** Persistence, navigation wiring, animations beyond spring ring, tests. Not compiled in this environment (no Xcode on Windows) — see audit report.

## Success Criteria

- [ ] iOS HIG conventions: large title, grouped inset list, system materials/colors
- [ ] Dynamic Type support (semantic fonts only — `.headline`, `.subheadline`, etc.)
- [ ] VoiceOver: ring has combined label, week dots have per-item labels, controls native
- [ ] Reduce Motion respected on ring animation
- [ ] Destructive action uses `Button(role: .destructive)`
- [ ] No custom colors — semantic system colors so Dark Mode/Increase Contrast work free

## Assumptions

- Data passed in as a value type (`Habit` struct); view is stateless apart from `@State` toggle.
- Single screen, pushed via `NavigationStack`.
