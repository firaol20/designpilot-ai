# Color System: Palette Construction

## Purpose

Build a complete, applicable color palette from scratch — not a 4-swatch generator output. A real palette covers every role the UI will need: brand color, notifications, surfaces, text, borders.

## When to Use

- Starting a new product's visual direction (Direct stage).
- When no brand palette exists.
- When an existing palette lacks semantic colors or neutral ramp.

## When NOT to Use

- Brand guidelines already define the palette — adapt it, don't rebuild.
- Quick throwaway prototypes — a primary + neutrals is enough there.

## Construction Process

Work in HSL — tints/shades are lightness adjustments.

1. **Primary color** — chosen by *color psychology*, not taste. See the per-hue notes in `references/visual-design.md` and the domain palettes (`fintech.md`, `developer-tools.md`, etc.). This color carries buttons, links, focus rings, brand moments.
2. **Secondary color** (optional) — for secondary actions or a second brand hue. One primary is enough for most products.
3. **Notification colors** — success (green), warning (orange/amber), error (red). **Conflict rule**: if your primary IS green/orange/red, shift the notification hue slightly so they stay distinguishable (e.g., primary `#3E8EF4`-style blue vs success `#64BC26`-style green — different enough to read as different roles).
4. **Tints** — every color so far, +10% lightness per step, until near-white. Tints serve backgrounds, hover washes, subtle fills.
5. **Shades** — every color so far, −10% lightness per step. Shades serve pressed states, dark surfaces, text-on-light variants. Drop any step that collapses to pure black/gray — nudge lightness up instead.
6. **Grayscale** — derive from the primary for cohesion: set saturation ~20 and lightness ~10 for the darkest neutral, then step +10% lightness to white. Warm primaries → warm grays; cool → cool grays; set saturation 0 for fully neutral.
7. **Assign use cases** — map each color to roles (primary → buttons/focus, darkest gray → body text, lightest → background). Skip the 60-30-10 formula; explicit role assignment beats ratio math.
8. You don't have to use every swatch — the palette is a toolkit, not a checklist.

## Pairing Rules (Color Wheel)

| Scheme | Structure | Character | UI caution |
|---|---|---|---|
| Monochromatic | One hue + tints/shades | Calm, easy, brandable | Safest default |
| Analogous | 3 neighboring hues | Natural, harmonious | Low contrast — verify text pairs |
| Complementary | Opposite hues | High energy | Use sparingly — one dominates, other accents |
| Split-complementary | 1 hue + 2 adjacent to its complement | Vibrant but controlled | Good accent pairing |
| Triadic | 3 evenly spaced hues | Bold, playful | Needs strong neutral base |
| Rectangular | 2 complementary pairs | Rich, complex | Only one pair should dominate |

## Hard Rules

- **Never pure `#000000` for text** — use the darkest shade (~`#1F1F1F` or your gray-900); pure black on white is harsh.
- **Don't build UI on black + white alone first** — wireframe in neutrals, then add the palette.
- **Every foreground/background pair needs WCAG contrast** — verify, don't eyeball. ~4.5% of users are color-blind; never encode meaning in color alone.
- **Test on real devices** — a palette that looks good on a calibrated monitor can fail in sunlight on a budget phone.

## Checklist

- [ ] Primary chosen for meaning (psychology/domain), not preference.
- [ ] Success/warning/error defined and distinguishable from primary.
- [ ] Tints, shades, and a full grayscale ramp exist.
- [ ] Every swatch has an assigned role.
- [ ] No pure-black text; contrast ratios verified for all text pairs.
- [ ] Dark-mode variant planned if the product ships one.
