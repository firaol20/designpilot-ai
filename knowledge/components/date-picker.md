# Component — Date Picker

> Date and date-range selection: forms, filters, booking, reports.

## Purpose

Date pickers are high-friction inputs — the hardest form control to get right. The right choice depends on context: a birthdate needs a calendar; a report range needs quick presets; a flight search needs month navigation. Most date-entry failures come from forcing one pattern everywhere.

## Choosing the Pattern

| Context | Recommended pattern |
|---|---|
| Known-ish date (birthdate, anniversary) | Dropdowns or segmented input (MM/DD/YYYY) — faster than calendar |
| Near-future date (booking, scheduling) | Calendar popover with quick presets (Today, Tomorrow) |
| Date range (reports, filters) | Dual-month range calendar + preset ranges (7d/30d/90d) |
| Single date in a list row | Inline compact calendar or native `input[type=date]` |
| Time + date | Separate time input; don't cram into one field |

## Anatomy (calendar popover)

- **Header**: month/year with prev/next navigation (keyboard: arrow keys move, PageUp/Down months).
- **Grid**: 7 columns × 6 rows; weekday headers; day numbers.
- **States per day**: default, hover, today (ring/underline — not fill), selected (filled), disabled (muted, not just gray — also `aria-disabled`), range-start/end (filled), in-range (soft fill).
- **Footer** (optional): Clear / Today shortcuts.

## Rules

- **Min/max dates**: disable out-of-range days visibly AND prevent selection; show hint text ("Available from Dec 1").
- **Keyboard**: full arrow-key navigation, Enter selects, Escape closes, focus returns to trigger. This is non-negotiable for a11y.
- **Mobile**: prefer native pickers (`input[type=date]`) on small screens — OS pickers beat custom ones for touch.
- **Display format**: show selected date in locale-appropriate format; store ISO internally.
- **Ranges**: highlight the span, not just endpoints; show start/end labels clearly.
- **Don't block typing**: allow manual date entry alongside the calendar — power users prefer it.

## Accessibility

- Grid uses `role="grid"` with `gridcell` days, `aria-selected` on chosen day.
- Each day button has accessible name including full date ("December 23, 2026").
- Disabled days explained (tooltip or sr-only text: "unavailable").
- Focus visible on every navigable element.
- Announce selection changes (`aria-live` on the trigger's value).

## Platform Notes

- **iOS**: `UIDatePicker` in `.compact`/`.inline` styles; wheels for time.
- **Android**: Material date picker dialog; range picker variant.
- **Web**: native `input[type=date]`/`date-range` where acceptable; custom calendar only when UX demands it.

## Checklist

- [ ] Pattern matches context (birthdate ≠ booking ≠ report range)
- [ ] Keyboard fully navigable with visible focus
- [ ] Today indicated distinctly from selected
- [ ] Disabled dates explained, not just grayed
- [ ] Min/max enforced in UI and logic
- [ ] Manual entry allowed where sensible
- [ ] Mobile uses native picker or touch-optimized grid
- [ ] Selection announced to screen readers
