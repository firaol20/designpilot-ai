# Stack: React

React implementation conventions for design work. Load this when implementing UI in React (web). For Next.js-specific guidance, also load `nextjs.md`.

## 1. Component Design

- Functional components with hooks; keep components focused on one responsibility.
- Extract repeated UI into reusable components — this is where design consistency is enforced or lost.
- Props should express variants (`variant`, `size`) rather than raw style overrides where a design system exists.
- Keep presentational components separate from data/logic where practical.

## 2. Styling Approaches

Detect the project's existing approach and follow it — do not introduce a second styling system:

- **CSS Modules / plain CSS**: co-locate `.module.css` files; use class composition.
- **CSS-in-JS** (styled-components, emotion): follow existing theming patterns (`ThemeProvider`, tokens).
- **Tailwind**: utility-first; load `tailwind.md` and use design tokens mapped to utilities, not arbitrary values.
- **Design system library** (MUI, Chakra, shadcn, etc.): use its components and theme tokens; never fight the library with overrides.

## 3. Design Tokens in React

- Tokens should live in one module (JS object, CSS custom properties, or theme config) imported everywhere.
- Prefer CSS custom properties for runtime theming; JS tokens for JS-driven logic.
- Never hardcode hex colors, pixel spacing, or font sizes in components when tokens exist.

## 4. State and Interaction

- Local UI state (open/closed, hover) stays local; server state via the project's data layer (React Query, SWR, Redux, etc.).
- Every interactive element needs all states: loading, error, disabled, empty — implement them, don't leave TODOs.
- Controlled inputs for forms; don't fight React's model with uncontrolled + manual DOM reads.

## 5. Accessibility in React

- Semantic HTML first; ARIA only to fill gaps.
- `button` for actions, `a` for navigation — never `div onClick`.
- Manage focus for modals, dropdowns, and route changes (`useRef`, focus traps, `autoFocus` deliberately).
- Announce dynamic updates with live regions where needed.

## 6. Performance

- `React.memo`, `useMemo`, `useCallback` only where profiling shows need — premature memoization hurts readability.
- Virtualize long lists (`react-window`, `react-virtual`, or library equivalents).
- Code-split heavy components/routes; lazy-load below-fold content.
- Images: explicit dimensions, modern formats, lazy loading.

## 7. Anti-Patterns

- Inline styles for anything non-trivial.
- Prop drilling theme/style values instead of context/tokens.
- `useEffect` for derived state or event handling.
- Giant components doing layout + logic + styling.
- Bypassing the design system with one-off styled components.
