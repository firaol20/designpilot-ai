# Responsive Design

Designing interfaces that work across screen sizes and input methods. Load this file for any multi-device interface work.

## 1. Core Strategy

- **Mobile-first**: design the smallest, most constrained layout first, then enhance upward. This forces prioritization — the small screen shows only what matters.
- **Content-driven breakpoints**: choose breakpoints where the content actually breaks, not at device widths (767px "tablet" is a myth). Common practice: ~640px (large phone/small tablet), ~768–1024px (tablet), ~1280px+ (desktop).
- **Fluid before fixed**: use relative units, flex/grid, and min/max constraints so layouts adapt continuously rather than jumping at breakpoints.

## 2. Layout Techniques

- **Flexbox**: one-dimensional distribution — nav bars, button groups, simple rows/columns.
- **CSS Grid**: two-dimensional page structure — dashboards, card grids, app shells.
- **Container queries**: style a component based on its own width, not the viewport — the correct tool for reusable components. Fallback to viewport media queries where unsupported.
- **Intrinsic sizing**: `min()`, `max()`, `clamp()` for fluid type and spacing without breakpoint jumps.

## 3. Adaptation Patterns

When space shrinks, content must transform predictably:

- **Navigation**: horizontal links → hamburger/drawer, or bottom tab bar on mobile apps.
- **Multi-column → stacked**: sidebars move below content or become drawers.
- **Tables → cards or horizontal scroll**: never squeeze a data table into unreadability; reorder columns by priority or transform rows into cards.
- **Dense controls → progressive disclosure**: secondary actions move into menus.
- **Images/media**: scale with `max-width: 100%`, use `srcset`/`picture` for resolution, maintain aspect ratios to prevent layout shift.

## 4. Touch and Input

- Touch targets: minimum 44×44pt (Apple) / 48×48dp (Google); space them so adjacent targets don't overlap.
- Hover does not exist on touch — every hover-revealed action needs a tap-accessible equivalent.
- Avoid hover-only affordances entirely on mobile-primary interfaces.
- Input types should summon the right keyboard (`inputmode`, `type="email"`, etc.).

## 5. Typography Across Sizes

- Body text minimum ~16px on mobile (smaller triggers iOS zoom on focus).
- Use `clamp()` for fluid headings that scale with viewport.
- Line length caps (`max-width` on text containers) matter more on wide screens, not small ones.

## 6. Common Failure Modes

- Fixed widths (`width: 1200px`) breaking small screens.
- Viewport units ignoring mobile browser chrome (`100vh` issues — prefer `dvh`/`svh` or flex layouts).
- Horizontal overflow from unbreakable content (long URLs, tables, code blocks) — contain with `overflow-wrap`, scroll containers, or truncation.
- Breakpoints added reactively per bug instead of designed from content.
- Desktop-first design "squeezed" to mobile — stacking without rethinking hierarchy.

## 7. Responsive Checklist

- [ ] Layout works at ~320px, ~768px, ~1024px, and ~1440px+.
- [ ] No horizontal scrolling on any target viewport.
- [ ] Touch targets ≥44px with adequate spacing.
- [ ] Navigation has a mobile-appropriate pattern.
- [ ] Tables/lists transform gracefully.
- [ ] Images scale without distortion or layout shift.
- [ ] Text remains readable without zooming.
