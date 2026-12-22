# Design — Interface Structure Workflow

## Purpose

Design is the fourth stage of the DesignPilot methodology.

Its purpose is to translate the design brief and visual direction into a concrete interface plan: what appears where, how information is prioritized, which components exist, and how everything behaves across states and screen sizes.

The guiding principle is:

**Structure serves the user's goal. Decoration serves the direction. Neither may contradict the other.**

This stage produces the plan that Implement follows. It is where UX decisions become concrete.

## 1. When to Use This Stage

Run Design after Direct, before Implement.

For small changes, this stage may be a short structured plan rather than a full document — but the thinking (hierarchy, states, responsive) is still required.

## 2. Inputs

- The design brief from Define.
- The visual direction spec from Direct.
- Discovery findings: existing components, routes, patterns, and conventions.
- Relevant platform and reference files.

## 3. What to Produce

### 3.1 Information Architecture

- What content and actions exist on this interface.
- How they are grouped and ordered.
- What is primary, secondary, and tertiary.
- Navigation structure if the interface introduces or changes navigation.

Load `references/ux-principles.md` for navigation and IA patterns.

### 3.2 Layout Hierarchy

- Page/screen structure: regions, columns, containment.
- Visual weight distribution: what dominates, what recedes.
- Reading and scanning order — does the eye land where the goal requires?
- Responsive strategy: how the layout adapts at each breakpoint — see `references/responsive-design.md`.

### 3.3 Component Breakdown

For each component needed:

- What it is and what it does.
- Which existing project component it maps to, if any.
- Which states it must support: default, hover, focus, active, disabled, loading, error, empty.
- What design tokens it uses.

Reuse existing components wherever they can serve the need. Inventing a new component when an existing one works creates inconsistency.

### 3.4 Interaction and State Design

For every interactive element:

- What happens on each action.
- What feedback the user receives: immediate, loading, success, error.
- Empty states: what the interface shows when there is no data.
- Loading states: skeletons, spinners, or progressive rendering — chosen deliberately.
- Error states: what went wrong and what the user can do about it.

Load `references/ux-principles.md` for feedback patterns and `references/interaction-motion.md` for motion decisions.

### 3.5 Accessibility Requirements

Identify accessibility requirements during planning, not as an afterthought:

- Semantic structure and landmarks.
- Keyboard navigation paths.
- Focus management for dynamic content.
- Contrast requirements from the Direct stage.
- Screen reader considerations for non-obvious UI.

Load `references/accessibility.md`.

## 4. Output: Interface Plan

Produce a structured plan. For small tasks this can be a section of your response; for larger tasks write it to a file in the project (following project conventions for docs, or a temporary plan file).

The plan must contain:

- Information architecture summary.
- Layout description per breakpoint or screen size.
- Component inventory with states.
- Interaction and feedback mapping.
- Accessibility checklist items.
- Explicit list of existing components to reuse.
- Any new components to be created, with justification.

## 5. Stage Rules

1. Every layout decision must serve the brief's primary goal.
2. Every component must justify its existence — no decorative complexity without function.
3. Plan all states, not just the happy path.
4. Reuse before inventing.
5. Plan for the smallest supported screen first, then enhance upward.
6. Do not write implementation code in this stage.
7. Do not modify existing files in this stage.

## 6. Completion Criteria

Design is complete when:

- Information architecture is defined.
- Layout is described for each relevant screen size.
- Every component has been inventoried with its states.
- Every interaction has defined feedback.
- Empty, loading, and error states are planned.
- Accessibility requirements are identified.
- The reuse-vs-create decision is explicit for every component.

**Do not proceed to the Implement stage until the interface plan is complete.**
