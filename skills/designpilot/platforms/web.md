# Platform: Web

Web interface conventions. Load this when the target is a website or web app (desktop and mobile browsers).

## 1. Layout and Structure

- Responsive by default — see `references/responsive-design.md`.
- Contain content width on large screens (`max-width` containers, typically 1200–1440px for content).
- Sticky headers for primary navigation on content-heavy sites; app shells may differ.

## 2. Navigation Conventions

- Top horizontal nav for ≤6 destinations; "More" overflow beyond that.
- Mobile web: hamburger or condensed nav; bottom tab bars appear in app-like web apps (PWAs).
- Breadcrumbs for deep hierarchies; pagination or infinite scroll for long lists (choose deliberately — infinite scroll harms findability and footer access).
- External links opening new tabs need warning; prefer same-tab navigation.

## 3. Interaction Conventions

- **Hover states** exist on desktop — use them for affordance, but never as the only way to access content or actions.
- Pointer cursor on clickable elements; `cursor: pointer` on buttons/links.
- Right-click should not be required for primary functionality.
- Keyboard: Tab order logical, Enter activates, Escape closes overlays, arrow keys in composite widgets (menus, tabs, lists).
- Focus must always be visible — style `:focus-visible`, not just `:focus`.

## 4. Forms on Web

- Use correct `type` and `inputmode` attributes for mobile keyboards.
- `autocomplete` attributes for names, addresses, payments — enables password managers and autofill.
- Submit on Enter within single-purpose forms; prevent accidental submits.
- Show validation errors inline; preserve user input on error.

## 5. Typography and Rendering

- System font stacks are fast and native-feeling; web fonts need `font-display: swap` and limited weights.
- Respect `prefers-color-scheme` if supporting dark mode; respect `prefers-reduced-motion`.
- Avoid layout shift: set dimensions on images/media, reserve space for async content.

## 6. Performance Expectations

- Web users expect fast loads: optimize images, code-split routes, lazy-load below-fold content.
- Core Web Vitals matter: LCP <2.5s, INP <200ms, CLS <0.1.
- Test on real mid-range devices and throttled networks, not just desktop Chrome.

## 7. Web-Specific Anti-Patterns

- Hover-only menus on mobile.
- `window.confirm`/`alert` for routine interactions.
- Blocking the UI during async operations without feedback.
- Fixed pixel layouts that break on zoom or small screens.
- Carousels that auto-advance without controls.
