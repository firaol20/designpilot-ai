# Design Systems

Tokens, theming, component architecture, and consistency at scale. Load this file when working with or creating design tokens, themes, or shared components.

Deeper material lives in `knowledge/design-systems/`: visual-language audits, component taxonomy and documentation, rollout/adoption strategy, and system health (docs discipline, versioning, performance, governance).

## 1. Design Tokens

Tokens are the atomic design decisions, named and stored as data.

### Token layers

1. **Primitive tokens** — raw values: `blue-500: #3B82F6`, `space-4: 16px`. These are internal; components should rarely use them directly.
2. **Semantic tokens** — purpose-driven aliases: `color-action-primary: var(--blue-500)`, `color-text-primary`, `color-bg-surface`. Components consume these.
3. **Component tokens** — component-scoped values where needed: `button-bg-hover`, `card-padding`.

The layering matters: swap the primitive and the whole system re-themes. Hardcode a hex value anywhere and theming breaks.

### Token categories

- Color (primitive scales + semantic roles)
- Typography (families, sizes, weights, line-heights)
- Spacing (scale)
- Border radius
- Shadows / elevation
- Borders / strokes
- Motion (durations, easings)
- Z-index layers
- Breakpoints (where the system changes, not just screen sizes)

### Token rules

- Name tokens by purpose (`color-text-muted`), not appearance (`gray-400`) — except in the primitive layer.
- One source of truth: tokens defined once, consumed everywhere.
- Token files should be framework-agnostic where possible (JSON, CSS custom properties, or platform equivalents).
- Validate token files with `scripts/validate_tokens.py`.

## 2. Theming

- Themes are token value sets, not separate code. Light/dark/high-contrast should be the same structure with different values.
- Semantic tokens make theming possible: `color-bg` resolves differently per theme while component code stays identical.
- Test every theme for contrast independently — a palette that works in light mode often fails in dark.
- Theme switching should be instant and consistent across the whole app.

## 3. Component Architecture

- **Atomic structure**: atoms (button, input) → molecules (form field, card) → organisms (header, dashboard). Not every project needs all three levels — match the project's existing granularity.
- Components should be **self-contained**: own their styles, states, and tokens; accept data via props/parameters.
- **Variants over one-offs**: a `Button` with `variant="primary|secondary|ghost"` beats `PrimaryButton`, `SecondaryButton`, `GhostButton`.
- **Composition over configuration**: prefer slots/children patterns over prop explosion.
- Every component must define its states: default, hover, focus, active, disabled, loading, error — and document them.

## 4. Consistency Rules

- Same UI purpose → same component, everywhere. If two buttons look different, one is wrong.
- New patterns require justification: reuse an existing component or consciously extend the system.
- Document component usage: when to use which variant, do's and don'ts.
- Consistency includes interaction patterns — if cards are clickable in one place, they behave the same everywhere.

## 5. Responsive Systems

- Breakpoints belong in tokens, not scattered through components.
- Prefer container queries / component-level responsiveness over viewport-only breakpoints where the platform supports it.
- Design the smallest layout first, then enhance — mobile-first as a method, not just a media query order.

## 6. Versioning and Evolution

- Token and component changes should be deliberate and documented.
- Deprecate gradually: support old usage while migrating, don't break silently.
- When the system grows, keep the core stable — churn at the edges, not the foundation.

## 7. Anti-Patterns

- Hardcoded values bypassing tokens.
- Themes implemented as conditional logic throughout components instead of token values.
- Component props that restyle everything (`color`, `size`, `theme` overrides) — variants exist for this.
- Duplicate components for "just this once" — exceptions erode systems.
- A design system documented but not enforced.
