# Color System — E-commerce / Retail

> For shopping, retail, and conversion-focused consumer products.

## Purpose

Retail color systems balance **appetite/appeal** (warmth, energy) with **trust** (clear pricing, legible specs, safe checkout). Unlike fintech (trust-first, cool) or devtools (dark, dense), retail palettes lean warm and energetic — but must keep semantic discipline: sale prices, errors, and confirmations still need consistent meaning.

## Palette Guidance

### Recommended structure

- **Canvas**: warm neutral (cream, warm gray) — never stark white; warmth reads "shop", white reads "form".
- **Surface**: white or near-white for product cards and checkout.
- **Ink**: warm near-black (`#2B2118`-ish) — pairs with warm canvas.
- **Primary/action**: one confident warm or cool accent. Warm (terracotta, coral, amber) suits lifestyle/fashion; cool (blue, teal) suits electronics/specs. Pick ONE and commit.
- **Sale/discount**: reserved semantic red or accent — never the primary brand color (confuses "click" with "discount").
- **Rating stars**: dedicated warm gold/amber — functional only.
- **Borders**: warm hairlines (`#E8E0D0`-ish) — cooler grays feel clinical in retail.

### What to avoid

- **Purple/blue gradients** — the generic dropshipping look.
- **Pure red as primary CTA** — reads "error" or "clearance"; use a warmer action color.
- **Emoji as iconography** — product categories need real icons or imagery.
- **Rainbow category colors** — if categories need color-coding, use a controlled 4–6 hue set with consistent lightness/chroma, not arbitrary brights.

## Semantic Color Rules

| Meaning | Convention |
|---|---|
| Price / value | Ink or accent — never red unless on sale |
| Sale price / discount | Semantic red or dedicated sale color + strikethrough compare-at |
| Rating | Warm gold stars; count in muted text |
| In stock | Green text/dot |
| Low stock | Amber — urgency without panic |
| Out of stock | Muted gray + disabled CTA (not red — it's not an error) |
| Cart count / badge | Accent fill, white text |
| Error (form/checkout) | Semantic red + icon + text (never color alone) |

## Accessibility Notes

- Price text needs 4.5:1 — small sale prices in light red on white often fail; use darker sale red.
- Strikethrough compare-at prices must still meet contrast (they're informational).
- Star ratings need text alternative ("4.8 out of 5") — color-only stars fail.
- Sale badges: don't rely on red alone — pair with "SALE" text or % label.

## Platform Notes

- **Mobile commerce**: sticky CTA bars are expected; keep them slim (64–72px) and non-obtrusive.
- **Desktop**: hover states on product cards (lift or border), but all critical info must be visible without hover.
- **Dark mode**: retail dark mode is rare; if supported, warm darks (not pure black) preserve the "shop" feel.

## Checklist

- [ ] Canvas is warm neutral, not stark white or gradient
- [ ] One action color; sale/discount color is separate and semantic
- [ ] Price hierarchy clear: current price dominant, compare-at muted+struck
- [ ] Star ratings have text alternatives
- [ ] Stock states use correct semantics (green/amber/gray, not red for OOS)
- [ ] All text pairs ≥4.5:1 including small sale prices
- [ ] No purple/blue gradients, no emoji iconography
