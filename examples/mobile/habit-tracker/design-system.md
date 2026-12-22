# Design System — Steady Habit Tracker

## Design Thesis

Habit apps usually shout — streak flames, red missed-day warnings, confetti. **Steady whispers.** The direction is "calm instrument": warm paper background, deep sage primary, generous whitespace, soft geometry. Progress is shown as quiet accumulation (rings, dots) rather than scores. The emotional design goal is *relief*, not *drive*.

## Identity & Aesthetic

- **Personality:** Calm, trustworthy, gentle — a wellness tool, not a drill sergeant.
- **Anti-references (explicitly avoided):** streak-loss warnings ("don't break your streak!"), red/orange urgency colors, gamified points/badges, confetti, emoji, dark-mode-neon wellness aesthetic.
- **Distinctive move:** the weekly view is a row of soft dots (filled = done) rather than a chart — progress as texture, not data.

## Platform Notes (from `platforms/ios.md` + `platforms/android.md`)

- 44pt minimum touch targets throughout.
- Bottom tab bar with 3–5 items, icon+label, active tint.
- `env(safe-area-inset-*)` padding for notch/home-indicator devices.
- System-feel typography scale; no custom display fonts needed at this density.
- Subtle haptic-style micro-interactions (scale on check) — 150ms, ease-out.
- Cards use grouped-list convention (inset grouped style) rather than floating web cards.

## Typography

- **Family**: system sans (`-apple-system, "SF Pro", "Segoe UI", Roboto`).
- **Scale**:

| Role | Size | Weight | Notes |
|---|---|---|---|
| Greeting | 28px | 700 | serif optional — system sans kept for native feel |
| Date | 15px | 500 | muted |
| Habit name | 17px | 600 | |
| Habit meta | 13px | 400 | muted (streak, time) |
| Progress numbers | 20px | 700 | tabular |
| Tab labels | 10px | 600 | |

## Color

| Token | Value | Role |
|---|---|---|
| canvas | `#F6F4EE` | Warm paper — calm, not clinical white |
| surface | `#FFFFFF` | Grouped cards |
| ink | `#2E332B` | Deep sage-black text |
| ink-soft | `#7A7F72` | Secondary |
| primary | `#5B7A5E` | Sage green — check action, progress, active tab |
| primary-soft | `#E4EBE2` | Selected/focus backgrounds |
| done | `#5B7A5E` | Completed state (same family as primary — intentional unity) |
| pending | `#D8D4C8` | Unfilled rings/dots |
| border | `#E8E4D8` | Hairlines |

- **No red anywhere** — missed habits are simply "not yet", shown neutrally.
- Sage green is the only chromatic color; everything else is warm neutral.

## Spacing & Layout

- **Scale**: 8px base — 8,16,24,32,48.
- **Layout**: single column, max-width 480px centered (mobile frame); grouped card list.
- **Cards**: `surface` bg, 12px radius, 1px `border`, 16px internal padding.
- **Progress ring**: SVG circle, 64px, stroke 8px, rounded caps.

## Component Language

- **Habit row**: circular check button (56px, ≥44pt target) + name + meta (streak "12 day streak", scheduled time) + chevron-free (whole row tappable).
- **Check button states**: pending = `border` ring with `primary` inner dot on hover-equivalent; done = `primary` fill + white check SVG + subtle scale bounce.
- **Progress ring**: center shows "3/4" or percentage; ring fills sage.
- **Week strip**: 7 day labels (M T W T F S S) + dot per day; today highlighted.
- **Bottom tabs**: Today (active, sage), Stats, Settings — SF-symbol-style SVG icons.
- **Header**: greeting + date + small avatar circle.

## Motion Principles

- Check-off: 180ms scale bounce (1→1.15→1) + fill transition; haptic buzz implied.
- Tab switch: instant (native feel).
- Screen entrance: none — apps don't animate in.
- `prefers-reduced-motion`: all transitions → instant.

## Relationship to Existing System

None — greenfield mobile example. Tokens in `:root` custom properties.
