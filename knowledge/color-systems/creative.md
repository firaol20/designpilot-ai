# Color System — Creative / Expressive Products

> For portfolios, agencies, studios, arts, and brands where personality IS the product.

## Purpose

Creative-industry color systems invert the usual rule: instead of restrained brand colors, they use **color as content**. The risk is chaos — this guide keeps expressiveness systematic: a strong neutral base, a small set of saturated "signal" colors used deliberately, and enough structure (grid, type, spacing) to hold the energy.

## When to Use

- Portfolios, agency sites, art/design studios, music/entertainment brands, campaign pages.
- NOT for tools, dashboards, docs, or checkout flows — those need the restraint of fintech/devtools palettes.

## Palette Guidance

### Recommended structure

- **Base neutrals (70%)**: warm or cool grays/off-whites — the canvas that lets color pop. One dark ink for text.
- **Signal colors (20–25%)**: 2–4 saturated hues chosen for brand meaning, not decoration. Each gets a defined role (e.g., "acid yellow = CTA", "ultraviolet = section marker", "hot pink = hover/focus").
- **Accent moments (5%)**: one wildcard — a gradient, a duotone image treatment, or a single loud section — used once per page max.

### Construction rules

- Signal colors must have consistent lightness/chroma within the set — mixing a pastel and a neon randomly looks muddy.
- Every signal color needs a semantic or structural role; if it doesn't mark something, it doesn't ship.
- Test the palette in greyscale: layout hierarchy should survive; color should amplify, not carry, structure.
- Dark sections are fine — pair with the signal colors, don't invert the whole palette.

### What to avoid

- **Every color at once** — expressiveness comes from contrast between loud and quiet, not uniform loudness.
- **Gradients as filler** — one deliberate gradient beats five background ones.
- **Neon on white** — low-contrast acid colors fail accessibility; use them on dark surfaces or for large elements only.
- **Color meaning overload** — if everything is colored, nothing is highlighted.

## Semantic Color Rules

Creative palettes still need function:

| Meaning | Convention |
|---|---|
| Links/actions | The primary signal color |
| Hover/focus | A second signal or darkened primary — must differ from default |
| Errors | A readable red that may clash with brand — that's OK, errors should stand out |
| Success | Green — can be muted if brand is loud |
| Selection/active nav | Signal color fill or underline |

## Accessibility Notes

- Saturated colors often fail contrast on white — put them on dark surfaces or use them for large text/graphics (3:1 threshold).
- Focus indicators must be visible against BOTH light and dark sections — a single focus color may not work everywhere; use a high-contrast outline.
- Don't encode meaning in hue alone in portfolios too — project categories still need labels.

## Platform Notes

- **Web**: scroll-driven reveals and hover states are expected; keep them fast (≤300ms) and respect reduced-motion.
- **Mobile**: large tap targets still apply; expressive layouts must collapse gracefully — don't let art direction break readability.
- **Performance**: creative sites often ship heavy assets — budget images/fonts; the palette can't fix a 8MB hero.

## Checklist

- [ ] 70/25/5 distribution: neutrals dominate, signals are rationed
- [ ] Each signal color has a defined role
- [ ] Palette survives greyscale (structure intact without color)
- [ ] Contrast verified per usage context (light vs dark sections)
- [ ] Focus states visible on all backgrounds
- [ ] One wildcard accent moment max per page
- [ ] Motion is fast and reduced-motion-safe
