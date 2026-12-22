# Visual Design

Color, typography, composition, and depth. Load this file when making visual identity decisions or reviewing visual quality.

## 1. Color Theory for Interfaces

### Color roles

Every palette needs defined roles, not just colors:

- **Primary** — the dominant brand/action color.
- **Secondary** — supporting accent, used sparingly.
- **Neutral scale** — backgrounds, surfaces, borders, and text grays.
- **Semantic colors** — success, warning, error, info. These carry meaning and must not be repurposed decoratively.

### Palette construction

- Start from a base hue; derive tints (lighter) and shades (darker) systematically.
- Define separate scales for light and dark mode — do not just invert.
- Keep chroma (saturation) consistent within a palette; mixing highly saturated and muted colors randomly looks muddy.
- A restrained palette (1 primary + neutrals + semantics) outperforms a rainbow.

### The 60-30-10 rule

A useful starting distribution:

- **60%** neutral/background — the canvas.
- **30%** secondary surfaces — cards, sidebars, secondary text containers.
- **10%** accent — primary actions, highlights, key data.

### Contrast and accessibility

- Text contrast minimums: 4.5:1 for normal text, 3:1 for large text (WCAG AA). See `accessibility.md`.
- Never signal meaning by color alone — pair with icon, text, or pattern.
- Test palettes in greyscale: if hierarchy survives without color, the structure is sound.

## 2. Typography Systems

Typography carries most of the information on a screen — it is the primary design material.

### Typeface selection

- One well-chosen family with weight/size contrast usually beats a pairing.
- If pairing: contrast deliberately (serif + sans, geometric + humanist) rather than picking two similar fonts.
- Prefer the project's existing typeface. Introducing a new font requires justification (loading cost, brand, character).
- Avoid overused defaults (Inter, Roboto, Arial) unless the context genuinely calls for them — or use them deliberately, not by accident.

### Type scale

- Use a modular scale (e.g., 1.25 major third, 1.333 perfect fourth) to generate sizes.
- Define roles, not just sizes: display, h1–h3, body, small, caption.
- Each role needs size, weight, line-height, and letter-spacing defined together.

### Readability rules

- Body line height: roughly 1.4–1.6 for most sans-serifs.
- Line length: 45–75 characters optimal for body text.
- Avoid all-caps for more than short labels.
- Use weight and size for hierarchy before reaching for color.

## 3. Layout Composition

- **Grid discipline**: align to columns; consistent gutters. Grids create order that random placement cannot.
- **Containment**: define page width (max-width containers) rather than letting content stretch edge-to-edge on large screens.
- **Visual weight**: distribute heavy elements (images, dark areas, dense text) so the page doesn't visibly sag to one side.
- **Focal points**: each view should offer a clear entry point for the eye.
- **Breathing room**: padding inside containers; margin between sections. Crowded interfaces feel cheap.

## 4. Shadows and Depth

Depth communicates layering:

- **Elevation levels**: define 2–4 shadow levels (e.g., none, subtle, raised, overlay) and use them consistently.
- Shadows should be soft and diffuse at low opacity — hard black shadows look dated.
- On dark backgrounds, elevation is often better expressed with lighter surfaces than shadows.
- Use borders as an alternative to shadows for subtle separation; shadows for elements that truly float (menus, modals, toasts).

## 5. Shape and Form

- Border radius is a brand signal: sharp = precise/technical, rounded = friendly/modern, pill = playful/consumer.
- Keep radii on a scale consistent with the spacing scale.
- Icon style should match the aesthetic: outline vs. filled, stroke weight, corner treatment.

## 6. Iconography

- **Never use emoji icons** in production interfaces — they scream "AI-generated" and are not accessible or platform-consistent.
- Use SVG icons or platform-provided icon systems — consistent stroke width, sizing, and alignment.
- Icons should be meaningful first, decorative second — abstract icons without clear metaphors are confusing.
- Icon style must match the aesthetic: geometric for precise products, rounded for friendly products.
- Never mix icon systems (outline + filled mixed randomly, emojis with SVGs).

## 7. Visual Styles Reference

Common identifiable styles — choose deliberately, not by default:

- **Minimal/utilitarian**: lots of whitespace, restrained color, clear type, few decorations.
- **Editorial**: strong typography, asymmetric layouts, generous imagery.
- **Glassmorphism**: translucent layers, blur — use sparingly; readability costs are real.
- **Brutalist**: raw structure, bold type, visible grid — niche, intentional.
- **Soft/neomorphic**: subtle shadows, low contrast — accessibility risks, use carefully.
- **Bold/expressive**: saturated color, large type, dynamic layouts — needs strong hierarchy discipline.

## 8. Visual Quality Checklist

- [ ] Palette has defined roles; semantics reserved for meaning.
- [ ] Contrast verified for all text pairs.
- [ ] Type scale is modular; roles defined with line-height.
- [ ] Spacing, radii, and shadows come from consistent scales.
- [ ] One focal point per view; hierarchy survives greyscale.
- [ ] Style is a deliberate choice, not a default.
- [ ] Icons are SVG or platform-native — never emojis.
- [ ] Icon style is consistent (stroke weight, sizing, matching aesthetic).
