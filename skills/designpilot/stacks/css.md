# Stack: CSS

Plain CSS / modern CSS conventions for design work. Load this when the project uses vanilla CSS, CSS modules, or lightweight styling without a utility framework.

## 1. Modern CSS Features

Use platform capabilities before reaching for workarounds:

- **Custom properties** (CSS variables) for tokens — theming, dark mode, runtime changes.
- **Flexbox and Grid** for layout — no floats, no clearfix hacks.
- **Container queries** for component-level responsiveness.
- **`clamp()`** for fluid type/spacing without media queries.
- **`:has()`**, `:is()`, `:where()` for modern selectors.
- **Logical properties** (`margin-inline-start`, `padding-block`) for RTL-friendly layouts.
- **`color-mix()`**, `oklch()` for color manipulation where supported.

## 2. Architecture

- **Custom properties as tokens**: define `--color-*`, `--space-*`, `--font-*`, `--radius-*`, `--shadow-*` once (typically `:root` + `[data-theme]` or media queries for themes).
- Component-scoped styles via CSS Modules or BEM-like naming — avoid global class collisions.
- Cascade layers (`@layer`) to control specificity order deliberately.
- Keep selectors shallow: `.card .title` beats `.page .section .wrapper .card .title`.

## 3. Responsive Design

- Mobile-first: base styles for smallest screens; `min-width` media queries enhance upward.
- Breakpoints should match the project's token system — don't invent new ones per component.
- `clamp()` and container queries reduce breakpoint count.
- Test at real widths, not just devtools presets.

## 4. Theming

```css
:root {
  --color-bg: #ffffff;
  --color-text: #111827;
}
[data-theme="dark"] {
  --color-bg: #0f172a;
  --color-text: #f1f5f9;
}
```

- Components consume `var(--color-bg)` — never hardcode colors.
- Theme via `data-theme` attributes or `prefers-color-scheme` media query.
- Test contrast in every theme independently.

## 5. Accessibility in CSS

- Never `outline: none` without a visible `:focus-visible` replacement.
- Respect `prefers-reduced-motion` — wrap animations/transitions.
- Respect `prefers-contrast` where supported.
- Ensure sufficient contrast for all text/background pairs.
- Don't hide content with `display: none` if it should be accessible; use `sr-only` techniques instead.

## 6. Performance

- Avoid expensive selectors (deep descendant chains, universal selectors).
- Animate `transform`/`opacity` only.
- `content-visibility: auto` for long pages of below-fold content.
- Critical CSS inline for above-fold; defer the rest.

## 7. Anti-Patterns

- `!important` as a first resort.
- ID selectors for styling.
- Inline `style=` attributes for anything non-trivial.
- Pixel-perfect fixed layouts that can't reflow.
- Vendor prefixes without autoprefixer/build tooling.
- z-index wars — establish a z-index scale in tokens.

## 8. Checklist

- [ ] Tokens via custom properties; no hardcoded values in components.
- [ ] Mobile-first responsive approach.
- [ ] Dark theme works via token swap.
- [ ] Focus-visible styles present.
- [ ] Reduced-motion respected.
- [ ] Logical properties where RTL matters.
