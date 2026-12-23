# Visual Language & Inventory

How to audit an existing UI and codify its visual language — the "what it looks like" layer of a design system. Run this during Discover when the project already has UI, or during Direct when establishing a new system's foundation.

## The two inventories

Before designing anything, take stock of what exists. Two separate inventories:

1. **Visual inventory** — the global attributes: colors, typography, spacing, images, visual form (elevation, radius, borders), motion, sound. This becomes the codified visual language.
2. **UI element inventory** — every actual component in production: buttons, cards, modals, forms. This becomes the component library. Screenshot every instance, gather the team, categorize and merge.

For existing projects, audit the CSS too: count unique colors, font sizes, font families, and spacing values. Dozens of near-identical blues and button permutations are design debt made visible.

## Visual language elements

Every visual decision in the system traces to these:

- **Color** — see `color-systems/palette-construction.md`. System-level rules: 1–3 brand primaries; neutrals (usually greys) for backgrounds and borders; a dedicated set for states (error, warning, success). **Use the same color for links and primary buttons** — users learn to recognize interactive elements by color. Color can also be wayfinding (object/product coding) but must survive color-blind users — never encode meaning in hue alone.
- **Typography** — most systems need only ~2 typefaces: one for headings+body, one monospace for code (a third for display headings only if the brand demands it). Base size **16px** (browser default, works with 4-based metrics). Body leading ~**1.4–1.5×** (WCAG recommends 1.5); tighten headings to ~**1.125–1.25×**. Thin/light weights only at larger sizes — legibility degrades fast.
- **Spacing & sizing** — a 4-based scale is the modern default (iOS/Android metrics, icon sizes, and 16px default font all divide cleanly). Horizontal spacing: 8-based works well. Vertical: 12-based pairs with 1.5 line-height at 16px (24px rhythm). Let elements size to content — avoid fixed widths/heights unless necessary. Occasional 1px-border alignment fixes are legitimate exceptions.
- **Images** — icons and illustrations in **SVG** for scalability; raster (JPG/PNG) only for photography. Set image max-widths (full/half/third) rather than fixed widths.
- **Iconography** — write guidelines *before* drawing: filled vs. outline, stroke weight, color count, sizes, and the art boundary inside the hit area. Utility/action icons (bell, cog) may be solid single-color while navigation icons can be more expressive — but the system must stay unified.
- **Illustrations** — a distinct style guide of their own; strongest use is empty states, loading screens, modals (Shopify's per-empty-state illustrations are the canonical example).
- **Visual form** — elevation/z-index, shadows, radius, borders, textures: ornamentation that must be standardized, not improvised per screen.
- **Motion & sound** — easy to forget because they're experienced differently, but inconsistent animation is as jarring as inconsistent color. Systematize durations/easings (see `patterns/microinteractions.md`).

## Token restraint

Tints and shades multiply fast. Keep the palette **slim** — every extra option is a chance for inconsistency. You can always add tokens later; removing them breaks usage. Same for typefaces: more fonts = more performance cost and visual noise.

## The audit mindset

The inventory exists to *reduce* choice, not catalog it. Merge near-duplicates ruthlessly: 38 unique text colors (Facebook's real CSS Stats finding) should become a scale of ~8. The goal is a system where any designer can pick a value confidently because wrong choices were designed out.
