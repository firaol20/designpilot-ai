# Implement — Build Workflow

## Purpose

Implement is the fifth stage of the DesignPilot methodology.

Its purpose is to translate the interface plan into working code using the project's existing technology, preserving all existing functionality.

The guiding principle is:

**Implement the plan faithfully within the project's conventions — do not redesign during implementation, and do not break what works.**

## 1. When to Use This Stage

Run Implement after Design. This is the only stage that modifies project code.

## 2. Inputs

- The interface plan from the Design stage.
- The visual direction spec from the Direct stage.
- Discovery findings: tech stack, components, tokens, conventions.
- Platform and stack guidance files.

Before writing code, load the relevant files:

- `platforms/<platform>.md` for the target platform.
- `stacks/<stack>.md` for the framework in use.
- `references/design-systems.md` if implementing tokens or theming.

## 3. Implementation Rules

### 3.1 Preserve What Works

- Do not modify unrelated functionality.
- Preserve routes, navigation structure, API contracts, and business logic.
- Do not change component APIs unless the task requires it.
- Do not refactor code outside the scope of the task.

### 3.2 Follow Project Conventions

- Use the project's existing component library and patterns.
- Use existing design tokens; introduce new tokens only through the project's token mechanism.
- Match the project's file organization, naming, and code style.
- Use libraries already in the project; do not add dependencies without clear need.

### 3.3 Faithful Execution

- Implement the plan from the Design stage — hierarchy, states, responsive behavior.
- Every planned state must exist in code: hover, focus, active, disabled, loading, error, empty.
- Use the tokens defined in the Direct stage, not improvised values.
- Match the platform conventions from the platform file.

### 3.4 Quality Requirements

- Semantic HTML and accessible component patterns.
- Keyboard navigable interactive elements.
- Visible focus indicators.
- Responsive behavior at all planned breakpoints.
- No layout shift from late-loading content where avoidable.
- Performance: avoid unnecessary re-renders, heavy assets, and blocking work.

## 4. Process

1. Confirm the plan and direction spec are complete before starting.
2. Load platform and stack guidance.
3. Implement structure and layout first, then components, then states and interactions.
4. Use existing components; create new ones only as planned.
5. Apply tokens for all colors, spacing, typography, and radii.
6. Implement responsive behavior per the plan.
7. Implement all interaction states.
8. Run the project's existing checks: typecheck, lint, build, tests.
9. Fix what your changes broke before proceeding to Verify.

## 5. Stage Rules

1. Do not redesign during implementation — if the plan is wrong, return to Design.
2. Do not add dependencies without clear justification.
3. Do not leave TODO placeholders in delivered code.
4. Do not claim a feature works without checking it.
5. Keep changes scoped to the task.
6. If project conventions conflict with the plan, prefer project conventions and note the deviation.

## 6. Completion Criteria

Implement is complete when:

- All planned components exist and are wired correctly.
- All planned states are implemented.
- Responsive behavior works at planned breakpoints.
- Project checks pass (typecheck, lint, build, tests) or failures are documented.
- No unrelated code was modified.
- The implementation faithfully reflects the plan and direction spec.

**Proceed to the Verify stage — implementation is not done until verified.**
