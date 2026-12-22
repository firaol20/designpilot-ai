# Example: Habit Tracker — Mobile App Screen

A complete DesignPilot run for a mobile app surface: the **home screen of "Steady"**, a habit-tracking app. Demonstrates mobile-platform conventions (touch targets, bottom navigation, safe areas, platform-appropriate density) distinct from the web examples.

## Files

- `design-brief.md` — Define stage output
- `design-system.md` — Direct stage output
- `index.html` — Implement stage output (mobile-first, single file)
- `audit-report.md` — Verify stage output

## What This Demonstrates

- Mobile-first thinking: 44pt+ touch targets, bottom tab bar, safe-area handling, one-handed reach
- A calm, non-gamified health-adjacent aesthetic (vs streak-pressure dark patterns)
- Progress visualization without chartjunk
- Platform guidance applied from `platforms/ios.md` conventions

## Try It

Open `index.html` in a browser at ~390px width, or serve the directory:

```
python -m http.server 8000
# → http://localhost:8000/examples/mobile/habit-tracker/index.html
```
