# Design System — Aurora Audio Product Page

## Design Thesis

Audio products sell on *feel* — the page should feel like holding the product. Direction: **warm studio neutral** — a cream canvas, deep espresso ink, one warm copper accent. Product visuals are CSS/SVG-rendered (headphone illustration) so the page stays self-contained. The layout borrows from premium DTC brands (Aesop, Nothing): generous whitespace, confident type, restrained color, editorial product presentation.

## Identity & Aesthetic

- **Personality:** Considered, premium-but-accessible, tactile.
- **Anti-references:** purple gradients, emoji, generic "SALE!" badges everywhere, carousel-with-dots-and-arrows mobile pattern, tiny gray disclaimer text.
- **Distinctive move:** the product itself is the hero — a large CSS-rendered headphone on a warm ground, with variant colors actually changing the product's accent color.

## Typography

- **Family**: system sans for UI; `Georgia, serif` for the product name/price moment (editorial accent, echoes Meridian example but different context).
- **Scale**:

| Role | Size | Weight | Notes |
|---|---|---|---|
| Product name | 28px | 700 serif | |
| Price | 24px | 700 | tabular-nums |
| Compare-at | 16px | 400 | strikethrough, muted |
| Body | 15px | 400 | |
| UI/labels | 13px | 600 | uppercase tracking for small labels |
| Caption | 12px | 500 | muted |

## Color

| Token | Value | Role |
|---|---|---|
| canvas | `#F5F1EA` | Warm cream page background |
| surface | `#FFFFFF` | Cards, gallery well |
| ink | `#221D19` | Primary text — warm black |
| ink-soft | `#6B6259` | Secondary |
| accent | `#B4552D` | Copper — CTA, variant selection, price emphasis |
| accent-soft | `#F3E4D8` | Selected swatch ring, badges |
| star | `#C9932B` | Review stars only |
| border | `#E3DCD0` | Hairlines — warm |

- Accent rationed: primary CTA, selected variant, star rating.
- Variant colors (product finishes): Obsidian `#2B2622`, Bone `#D8CFC0`, Sage `#7A8B6F`, Terracotta `#B4552D` — these are *product* colors, not UI colors.

## Spacing & Layout

- **Scale**: 8px base — 8,16,24,32,48,64.
- **Mobile**: single column, gallery → buy box → trust → reviews → related. Sticky bottom CTA bar.
- **Desktop (≥900px)**: two-column — sticky gallery left, buy box right.
- **Radius**: 10px cards, 999px pills for badges/quantity.
- **Elevation**: minimal — 1px borders + one soft shadow on sticky bar only.

## Component Language

- **Gallery**: single large view on mobile (thumbnails hidden or minimal); CSS headphone illustration changes accent per variant.
- **Variant swatches**: circular color dots with name labels; selected = accent ring + check.
- **Buy box**: price prominent, compare-at struck, quantity stepper, full-width accent CTA, trust row (shipping/returns/warranty icons+text).
- **Reviews**: stars (SVG, partial fill), rating distribution bars, 2–3 excerpt reviews.
- **Related products**: horizontal scroll row of mini cards.
- **Sticky CTA**: bottom bar on mobile with price + "Add to bag" — hides when buy box CTA visible? (simpler: always visible on mobile, content padded).

## Motion Principles

- 150ms ease for variant transitions (product accent color crossfade), cart button micro-feedback (brief scale/check), sticky bar slide-in on scroll.
- No carousels, no parallax, no confetti.

## Relationship to Existing System

None — greenfield benchmark. CSS custom properties in `:root`.
