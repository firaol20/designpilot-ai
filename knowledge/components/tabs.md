# Component: Tabs

## Purpose

Switches between parallel views or sections of content within the same page/context — without navigation.

## When to Use

- Organizing related content panels on one page (profile tabs, settings sections, dashboard views).
- Alternating between different representations of the same data (list/grid, day/week/month).
- When sections are peer-level and users switch between them frequently.

## When NOT to Use

- For sequential steps — that's a wizard (see `patterns/multi-step-forms.md`).
- For navigation between unrelated pages — that's nav, not tabs.
- When all tab content should be visible — tabs hide content; if users need everything at once, stack sections instead.

## Anatomy

- **Tab list**: horizontal row of tab labels; active tab visually distinct (underline, pill, color).
- **Tab panel**: content area showing the active tab's content.
- **Optional**: icons alongside labels, badge counts on tabs, overflow "More" for many tabs.

## Variants

| Variant | Best for |
|---|---|
| **Underline tabs** | Content-heavy, professional apps (Material style) |
| **Pill/enclosed tabs** | Compact UIs, toolbars, mobile |
| **Segmented control** | 2–5 options toggling views (iOS convention) |
| **Vertical tabs** | Many tabs, sidebar-adjacent layouts |

## Behavior Rules

- **Activation**: click activates; optional auto-activation on arrow-key focus (APG allows both — pick one and be consistent).
- **Keyboard**: arrow keys move between tabs; Enter/Space activates (manual) or focus activates (automatic).
- **State in URL**: tab selection deep-linkable where it represents a view state.
- **Tab count**: ≤7 visible comfortably; beyond that, overflow menu or rethink structure.
- **Panels lazy-load**: don't fetch/render inactive tab content until first visit where feasible.
- **Mobile**: horizontal scroll tabs or dropdown if many; segmented control for ≤4.

## States

- **Active**: clear visual distinction + `aria-selected="true"`.
- **Hover/focus**: subtle feedback.
- **Disabled**: tab exists but unavailable — explain why if not obvious.
- **Badge**: count indicator on tab (unread, errors) — clears appropriately.
- **Loading panel**: skeleton inside panel, tab itself stays responsive.

## Accessibility

- `role="tablist"`, `role="tab"`, `role="tabpanel"` with `aria-selected`, `aria-controls`, `aria-labelledby`.
- Keyboard arrow navigation between tabs.
- Focus visible on tabs.
- Panel labelled by its tab.
- Badge counts announced as part of tab name.

## Platform Notes

- **Web**: underline or pill tabs; Material/Bootstrap conventions common.
- **iOS**: segmented controls for view-switching; tab bar for top-level app sections (different pattern).
- **Android**: Material tabs (primary/secondary); scrollable tab row for many.
- **Flutter/RN**: `TabBar`/`DefaultTabController` or segmented controls; keep platform conventions.

## Anti-Patterns

- Tabs used as primary site navigation.
- More than ~7 tabs without overflow strategy.
- Tabs that look like buttons or buttons that behave like tabs.
- All tabs eagerly loaded (performance).
- Tab state lost on refresh without URL persistence where expected.
- Nested tabs (tabs within tabs) — flatten the structure.

## Checklist

- [ ] Tabs organize parallel content, not sequential steps.
- [ ] Active tab unmistakable.
- [ ] Keyboard arrow navigation works.
- [ ] Correct ARIA roles and states.
- [ ] Tab selection URL-persisted where appropriate.
- [ ] Overflow strategy for many tabs.
- [ ] Inactive panels lazy-load.
- [ ] Mobile uses scrollable/segmented variant.
