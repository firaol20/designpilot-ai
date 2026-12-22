# Design System — Meridian Landing Page

## Design Thesis

**"Field notebook for product data."** Meridian's category (product analytics) is saturated with blue-gradient, floating-card, emoji-icon SaaS templates. This direction rejects all of it: warm paper background, ink-black text, a single vermilion accent, and a serif display face — the visual language of a precise instrument, not a marketing template. It signals craft and seriousness to a skeptical PM audience.

## Identity & Aesthetic

- **Personality:** Precise, editorial, confident — a tool built by people who respect the reader's intelligence.
- **Density:** Editorial spacing — generous margins, asymmetric compositions, visible grid structure.
- **Anti-references (explicitly avoided):** purple/blue gradients, floating 3D cards, emoji icons, rounded-everything pills, glassmorphism, generic "trusted by" logo clouds with fake brands.

## Typography

- **Typeface pairing**: `Georgia, 'Times New Roman', serif` for display/headings (editorial authority) + system sans (`-apple-system, Segoe UI, Roboto`) for body/UI (clarity).
- **Scale** (1.25 ratio, base 16px):

| Role | Size | Weight | Line-height | Font |
|---|---|---|---|---|
| Display | 56px→40px mobile | 700 | 1.05 | Serif |
| H2 | 32px | 700 | 1.2 | Serif |
| H3 | 20px | 600 | 1.3 | Serif |
| Body | 17px | 400 | 1.65 | Sans |
| Small/UI | 14px | 500–600 | 1.4 | Sans |
| Caption | 12px | 600 | 1.3 | Sans, uppercase, +0.08em |

- **Measure**: body text capped at ~68ch.
- **Numerals**: tabular for metrics/prices.

## Color

| Token | Value | Role |
|---|---|---|
| `paper` | `#FAF7F2` | Page background — warm off-white, not pure white |
| `ink` | `#1A1815` | Primary text — warm near-black |
| `ink-soft` | `#5C574F` | Secondary text |
| `accent` | `#C8442C` | Vermilion — THE accent: CTAs, key highlights, one per view |
| `accent-dark` | `#A03824` | Hover/active |
| `line` | `#E4DDD2` | Hairline rules, borders — warm gray |
| `surface` | `#FFFFFF` | Cards/panels (used sparingly) |
| `dark` | `#1A1815` | Inverted sections (footer, final CTA) |

- **Distribution**: ~70% paper/ink, ~20% white surfaces, ~10% vermilion accent — the accent is rationed deliberately.
- **Contrast**: ink on paper ≈ 15:1; white on accent ≈ 5.2:1; all pairs AA+.
- **No gradients anywhere** — flat color is the point.

## Spacing & Layout

- **Scale**: 8px base — 8, 16, 24, 32, 48, 64, 96px.
- **Grid**: 12-column, 1200px max container, 24px gutters.
- **Signature move**: visible hairline rules (`1px solid line`) separating sections — editorial structure, not floating cards.
- **Radius**: near-zero (2–4px) — precision instrument, not soft consumer app.
- **Elevation**: none on content; subtle shadow only on dropdowns/menus if any.

## Component Language

- **Buttons**: rectangular, 2px radius, solid accent fill for primary; ink-outline for secondary. No pills.
- **Feature blocks**: numbered (01, 02, 03) with hairline top rules — editorial index style.
- **Metrics**: large serif numerals with small caps labels.
- **Icons**: inline SVG, 1.5px stroke, geometric — used only where meaning demands.
- **Customer quotes**: serif pull-quotes with attribution rules.

## Motion Principles

- **Minimal**: 150–200ms ease-out fades/slides on scroll-into-view for section reveals; no parallax, no bouncy springs.
- **Restraint is the brand**: this page should feel still, like a printed instrument manual.

## Relationship to Existing System

None — greenfield example. Tokens in `:root` CSS custom properties.
