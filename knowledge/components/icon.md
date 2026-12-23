# Component: Icon

## Purpose

Compress meaning into a scannable glyph — replaces or supports text so users parse interfaces faster.

## When to Use

- Navigation items, toolbar actions, status indicators, category markers.
- Anywhere scanning speed matters more than reading.

## When NOT to Use

- Actions whose meaning isn't universally understood — use a labeled button instead.
- Dense data where a text label is clearer than a metaphor.
- Decorative purposes — icons that mean nothing are noise.

## Two Types

| Type | Role | Example |
|---|---|---|
| **Clarifying** | Explains content, non-interactive | Category icons on product cards |
| **Interactive** | Performs an action — functionally a button | Heart/favorite, settings gear, search |

Interactive icons need everything buttons need: accessible name, focus state, adequate tap area — plus a label when the glyph isn't universally known.

## Styles

| Style | Character | Guidance |
|---|---|---|
| **Line** (stroke) | Light, modern, versatile | Default choice; pairs with most UI |
| **Filled** | Bold, high-visibility | Active/selected states, emphasis |
| **Duotone / broken / glassy** | Decorative, trendy | Avoid in utilitarian products; never mix styles |

Common pattern: filled icon for the *selected* nav item, line icons for the rest.

## Rules

- **Use a consistent icon pack** — never assemble icons ad-hoc from different sets; mismatched stroke widths and corner radii scream amateur.
- **Keep stroke width identical** across the set; match icon stroke to adjacent text weight when labeled (a nice-to-have, never at the cost of consistency).
- **Simple beats detailed** — icons must survive small sizes (16–24px). If detail disappears at 16px, simplify.
- **Consistent corner treatment** — all sharp or all rounded, matching the product's shape language.
- **Bounding box** — every icon sits in a fixed box (commonly 24×24); resize the box, not the glyph, to keep optically consistent sizing.
- **Labels**: universally known icons (home, search, profile) can go label-free — but all-or-nothing per context (don't label some tab bar items and not others). When in doubt, label.
- **Tap target ≥44×44px** even when the glyph is 20px — the hit area extends beyond the visible icon.
- **Icon + text beats icon alone** for anything ambiguous; after users learn the icon, they ignore the label anyway.

## Accessibility

- Interactive icons: `aria-label` (or visible label) mandatory.
- Decorative icons: `aria-hidden="true"`.
- Meaning must not rely on color alone (e.g., red vs gray heart needs shape/state difference too).

## Checklist

- [ ] Single icon family/pack, consistent stroke + corner style.
- [ ] Readable at 16px.
- [ ] Interactive icons have names, focus states, ≥44px targets.
- [ ] Ambiguous icons carry labels.
- [ ] No emoji as icons.
