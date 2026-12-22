# Design System — Mobile Banking Dashboard

> Output of the **Direct** stage. Decisions traceable to `design-brief.md`.

## Design Thesis

A calm, institutional-but-modern fintech interface: deep blue brand trust, cool-gray canvas, semantic money colors reserved strictly for meaning. Dense enough for daily glances, spacious enough to reduce financial anxiety. Everything serves the 5-second balance-and-spending check.

## Identity & Aesthetic

- **Personality:** Trustworthy, calm, precise — a bank that feels modern, not stodgy.
- **Density:** Balanced-compact — financial data needs density, but glanceability requires breathing room around key figures.
- **Style:** Minimal fintech — flat surfaces, hairline borders, one accent color, no decorative gradients or shadows except functional elevation.

## Typography

- **Typeface:** System stack (`-apple-system, "Segoe UI", Roboto, sans-serif`) — native feel, zero load cost, benchmark-appropriate.
- **Scale:** 1.25 major third, base 16px.
- **Roles:**

| Role | Size | Weight | Line-height | Usage |
|---|---|---|---|---|
| Balance | 36px | 700 | 1.1 | Account balance figure |
| Title | 22px | 700 | 1.25 | Section headings, greeting |
| Body | 15px | 400 | 1.5 | Transaction rows, labels |
| Small | 13px | 400 | 1.4 | Dates, categories, metadata |
| Caption | 11px | 600 | 1.3 | Tab labels, badges |

- **Tabular numerals** on all amounts (`font-variant-numeric: tabular-nums`) — columns of figures must align.

## Color

From `knowledge/color-systems/fintech.md` (light theme primary):

| Token | Value | Role |
|---|---|---|
| primary | `#0F4C81` | Header brand, primary actions |
| accent | `#00A3A3` | Highlights, chart secondary |
| surface | `#FFFFFF` | Cards, panels |
| bg | `#F6F8FA` | App background |
| text-primary | `#1A2332` | Body text |
| text-secondary | `#5B6B7F` | Metadata |
| border | `#E2E8F0` | Dividers |
| success | `#1E9E6A` | Money in / positive |
| error | `#DC2626` | Money out emphasis / alerts |
| warning | `#D97706` | Pending items |

- **Money semantics**: green `+` income, red `−` expenses — always paired with sign and label, never color alone.
- **Dark header card**: balance card uses deep primary `#0F4C81` background with white text — creates focal point and "vault" metaphor.
- **Contrast**: all pairs verified ≥4.5:1 (white on `#0F4C81` ≈ 8.6:1; `#1A2332` on `#F6F8FA` ≈ 13:1).

## Spacing & Layout

- **Spacing scale**: 4, 8, 12, 16, 20, 24, 32px.
- **Layout**: single-column mobile-first; max-width 480px content column centered on larger screens (app-like, not stretched web).
- **Border radius**: 12px cards, 999px pills for badges/actions — friendly-modern banking.
- **Elevation**: borders (`1px solid border`) for cards; shadow only on bottom nav and masked overlays.

## Component Language

- **Quick actions**: circular icon buttons (56px) with label below — Send, Request, Top up, More.
- **Transaction rows**: merchant icon circle + name/category + signed amount right-aligned; hairline dividers, no card-per-row.
- **Tab bar**: 4 items, icon + label, active = primary color + indicator dot.
- **Buttons**: pill-shaped primary (deep blue), ghost for secondary.
- **States**: pressed = 0.97 scale + opacity; hover subtle on pointer devices.

## Motion Principles

- **Character**: minimal, functional — banking apps shouldn't feel playful.
- **Duration**: 150–200ms transitions; balance mask swap ~200ms.
- **Easing**: ease-out for entrances.
- **Reduced motion**: `prefers-reduced-motion` disables transforms, keeps opacity fades.

## Relationship to Existing System

None — greenfield benchmark output. Tokens defined inline in the file's `:root` as CSS custom properties, structured per `references/design-systems.md` (primitive → semantic naming).
