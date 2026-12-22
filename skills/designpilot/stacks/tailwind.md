# Stack: Tailwind CSS

Tailwind implementation conventions. Load this when the project uses Tailwind. If the project uses plain CSS, see `css.md` instead.

## 1. Philosophy

- Utility-first: compose styles from utilities; extract components only when a pattern repeats meaningfully.
- Design tokens live in `tailwind.config` (theme extension) — colors, spacing, fonts, radii, shadows as named tokens.
- Arbitrary values (`w-[347px]`, `text-[#ff0000]`) are a code smell — if a value is needed twice, it's a token.

## 2. Token Mapping

- Map design tokens to Tailwind theme keys: `colors.brand.primary`, `spacing` scale, `fontFamily`, `borderRadius`, `boxShadow`, `transitionDuration`.
- Semantic color naming: `bg-surface`, `text-primary`, `border-default` — not `bg-blue-500` sprinkled in components.
- Dark mode: use `dark:` variant with CSS-variable-driven tokens so themes switch without rewriting classes.

## 3. Component Patterns

- Repeated utility strings → extract to components (`@apply` sparingly, or JS component wrappers, or template partials).
- `@apply` in CSS or shared class strings is acceptable for true primitives; don't rebuild Tailwind inside CSS files.
- Variant-driven APIs (`<Button variant="primary">`) keep call sites clean.

## 4. Responsive Design

- Mobile-first breakpoint prefixes: base styles for mobile, `sm:` `md:` `lg:` `xl:` enhance upward.
- Prefer flex/grid responsive utilities over fixed widths.
- `container` queries plugin or CSS container queries for component-level responsiveness.

## 5. Accessibility in Tailwind

- `focus-visible:` rings for keyboard focus — never remove outlines without replacement.
- `sr-only` for screen-reader-only text; `not-sr-only` to reveal on focus (skip links).
- Sufficient color contrast — check token pairs, not individual utilities.
- `motion-safe:`/`motion-reduce:` variants for animation preferences.

## 6. Common Mistakes

- Long utility soup that's unmaintainable — extract when a pattern repeats 3+ times.
- Arbitrary values bypassing the token system.
- `!important` overrides fighting specificity instead of fixing the source.
- Responsive classes that conflict (`w-full md:w-1/2` with wrong order — remember order matters: larger breakpoints later).
- Custom CSS files growing alongside Tailwind instead of using the system.

## 7. Checklist

- [ ] All colors/spacing/typography come from theme tokens.
- [ ] No arbitrary values that should be tokens.
- [ ] Mobile-first responsive classes.
- [ ] Focus-visible styles present on interactive elements.
- [ ] Dark mode via tokens, not hardcoded overrides.
- [ ] Repeated patterns extracted to components.
