# Component: Navigation

## Purpose

Shows users where they are and how to move through the product. Navigation is wayfinding — users should never wonder "where am I?" or "how do I get back?"

## When to Use

Every app with more than one destination needs navigation. The question is which pattern.

## Navigation Patterns by Context

| Pattern | Best for | Platform |
|---|---|---|
| **Top nav bar** | ≤6 destinations, content sites, dashboards | Web, desktop |
| **Sidebar** | Many sections, apps with persistent context | Web desktop, tablets |
| **Bottom tab bar** | 3–5 primary destinations, touch-first | iOS, Android, mobile web |
| **Navigation rail** | Medium screens, icon+label compact nav | Desktop/tablet |
| **Drawer/hamburger** | Overflow destinations, mobile space constraints | Mobile web, apps |
| **Breadcrumbs** | Deep hierarchies, file/detail paths | Web, desktop |
| **Back button** | Linear flows, detail views | Mobile, all |

## Anatomy

- **Brand/home**: logo or app name → returns to root.
- **Destinations**: labels (icons optional); active destination clearly marked.
- **Actions**: search, notifications, profile — right-aligned utilities.
- **Overflow**: "More" menu when destinations exceed the pattern's capacity.

## Visibility Types

Navigation falls into three visibility classes — choose deliberately:

| Type | Access | Capacity | Use for |
|---|---|---|---|
| **Visible** (tab bar / top nav) | Always on screen, zero extra taps | ~5 destinations max (7 absolute ceiling on desktop) | Primary destinations — the default choice |
| **Hidden** (drawer/sidebar/hamburger) | Requires a tap to open | More items + expandable groups | Secondary/overflow destinations, space-constrained apps |
| **Contextual** (links, tags, breadcrumbs-in-content) | Lives inside content | Unlimited | In-context jumps — hashtags, related links, "read more" |

**The rule**: visible navigation wins whenever destinations ≤5 — it costs nothing to access. Hidden navigation saves space but adds a tap and hides options; don't hide the 3 most-used destinations behind a hamburger. Many products combine: visible for primaries, hidden for the rest.

## Pattern Specs

- **Mobile tab bar**: bottom-anchored, full-width, ~60–84px tall including safe area; equal-width items; icon + label (labels all-or-nothing — never mix); selected state via color/indicator, unselected de-emphasized (reduced opacity). Account for gesture-bar safe area on modern phones.
- **Desktop top nav**: doesn't need full width — logo zone + nav zone + actions zone; buttons go at the END of the tab list, never between tabs; keep spacing measured to the tab edge, not the button text.
- **Sidebar (hidden nav)**: overlay ~60–70% dark scrim + panel 70–80% width on mobile; tap-outside closes it (an X is optional); panel items spaced by the spacing scale, not distributed to fill height; can carry secondary content (profile, settings, version).

## Rules

- **Show current location**: active state is non-negotiable — color, weight, indicator, or all three.
- **Stable ordering**: destinations don't reshuffle between pages.
- **Labels over icons alone**: icon-only nav requires tooltips and is slower to learn.
- **Back is sacred**: mobile back gestures/buttons must work predictably; never trap users.
- **Deep links land correctly**: URL → right screen with nav state reflecting it.

## Responsive Navigation

- **Desktop**: full sidebar/top nav with labels.
- **Tablet**: collapsed sidebar (icons) or rail.
- **Mobile**: bottom tab bar (apps) or hamburger (content sites); prioritize the 3–5 most-used destinations.

## States

- **Active**: visually distinct, `aria-current="page"`.
- **Hover/focus**: subtle feedback; focus visible for keyboard.
- **Badge**: notification count on a destination (see `patterns/notifications.md`).
- **Loading route**: navigation feedback during page transitions (spinner, skeleton, or pending state).

## Accessibility

- `<nav>` landmark with descriptive `aria-label` when multiple navs exist.
- Keyboard: Tab through destinations, Enter activates; arrow keys within tab bars (APG pattern).
- Mobile tab bars: proper tab semantics with selected state announced.
- Skip link for long nav blocks on content-heavy pages.

## Anti-Patterns

- Navigation that changes structure between pages.
- Hidden primary navigation behind hover-only menus on mobile.
- More than ~7 top-level destinations without grouping.
- Navigation items that aren't destinations (actions belong in toolbars/menus).
- Breadcrumbs that duplicate what back-button already does on mobile.

## Checklist

- [ ] Pattern matches platform and destination count.
- [ ] Current location always visible.
- [ ] Ordering stable across pages.
- [ ] Active state uses `aria-current`.
- [ ] Mobile pattern preserves access to primary destinations.
- [ ] Keyboard navigable with visible focus.
- [ ] Badge counts clear when content is seen.
