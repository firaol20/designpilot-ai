# Design System — Forkful Restaurant Discovery

## Design Thesis

Food delivery is a **hunger-driven, thumb-driven** context — the design should feel appetizing and effortless. Direction: warm appetite palette (cream canvas, tomato-red accent, fresh greens for ratings), chunky card-based layout with illustrated food visuals, and generous touch targets. Playful but not childish — think a well-designed deli menu, not a cartoon.

## Identity & Aesthetic

- **Personality:** Friendly, appetizing, quick — hungry people don't read, they scan.
- **Anti-references:** purple gradients, emoji food icons, generic gray cards, tiny text, hover-dependent interactions (it's touch).
- **Distinctive move:** each restaurant card gets a unique CSS/SVG food illustration tinted to its cuisine — color-coding cuisine at a glance.

## Typography

- **Family**: system sans, slightly rounded feel via weight choices; bold for names.
- **Scale** (mobile-dense):

| Role | Size | Weight | Notes |
|---|---|---|---|
| Restaurant name | 16px | 700 | one line, ellipsis |
| Meta line | 13px | 500 | rating·time·distance |
| Cuisine/price | 12.5px | 500 | muted |
| Promo badge | 11px | 700 | uppercase, accent bg |
| Section labels | 12px | 700 | uppercase tracking |

## Color

| Token | Value | Role |
|---|---|---|
| canvas | `#FFF8F0` | Warm cream — appetite-friendly |
| surface | `#FFFFFF` | Cards |
| ink | `#2B2118` | Warm near-black text |
| ink-soft | `#7A6E5E` | Secondary text |
| accent | `#E8490F` | Tomato — CTAs, promo badges, active states |
| accent-soft | `#FDEEE6` | Badge backgrounds |
| rating | `#1E9E50` | Star/rating green — trust signal |
| border | `#F0E4D5` | Warm hairlines |

- **Cuisine accent colors** on card illustrations only (pizza=amber, sushi=coral, etc.) — decorative, not semantic.
- Accent rationed: promo badges, active filter, primary actions.

## Spacing & Layout

- **Scale**: 8px base.
- **Layout**: top app bar (location + search) → filter chips → card list → bottom tab bar (fixed).
- **Cards**: horizontal layout — 96px illustrated thumb left, content right; full-width, 12px gaps; 14px radius.
- **Touch targets**: ≥44px everywhere; chips 36px min height with padding.

## Component Language

- **Restaurant card**: illustration thumb → name + rating stars → meta (★4.8 · 25–35 min · 1.2 mi) → cuisine tags + price tier ($) → promo badge if present.
- **Filter chips**: pill buttons; active = accent fill; horizontal scroll row.
- **Search**: rounded input with icon, sticky under app bar.
- **Bottom tabs**: Home (active), Orders, Favorites, Account — SVG icons + labels.
- **Skeletons**: shimmer cards matching layout, shown ~600ms on load.
- **Empty state**: centered illustration + "No restaurants match" + Clear filters button.

## Motion Principles

- 150ms card press scale (0.98), chip toggle instant, skeleton shimmer, tab bar static.
- No page transitions (single screen), no bouncing.

## Relationship to Existing System

None — greenfield benchmark. CSS custom properties in `:root`.
