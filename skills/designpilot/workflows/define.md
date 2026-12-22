# Define — Requirements Workflow

## Purpose

Define is the second stage of the DesignPilot methodology.

Its purpose is to understand exactly what needs to be designed, for whom, and why — before any visual or structural decisions are made.

The guiding principle is:

**Define the problem before solving it.**

This stage produces the design brief that every later stage depends on. A weak brief produces generic output; a precise brief produces purposeful design.

## 1. When to Use This Stage

Run Define after Discover, and before Direct.

Skip it only for trivial single-component changes where the requirement is already unambiguous — and even then, state the assumed requirement explicitly.

## 2. Inputs

Use the findings from the Discover stage:

- Product context and target users.
- Existing technology and design conventions.
- Relevant routes, screens, and components.
- Constraints discovered in the project.

Do not re-investigate the project during this stage unless a requirement forces it.

## 3. What to Determine

Answer each of the following. If the answer cannot be determined from the project or the user's request, ask a focused question or record it as an explicit assumption.

### What is being designed?

- The specific screen, component, flow, or system.
- Its scope boundaries — what is included and what is explicitly out of scope.

### Who is the user?

- Primary user persona or user type.
- Their context of use: device, environment, frequency, expertise level.
- What they are trying to accomplish.

### What is the primary goal?

- The single most important thing this interface must enable or communicate.
- Secondary goals, in priority order.

### What information matters most?

- The content or data that deserves visual priority.
- What can be de-emphasized, collapsed, or moved to secondary surfaces.

### What interactions are required?

- Primary actions (buttons, forms, navigation).
- Secondary actions.
- Expected feedback for each action: loading, success, error, empty.

### What constraints exist?

- Technical: framework, component library, API contracts, performance budgets.
- Design: existing design system, brand guidelines, platform conventions.
- Content: available data, required fields, localization needs.

### How will success be measured?

- Observable criteria: task completion, comprehension, conversion, accessibility compliance.
- If no success criteria exist, propose reasonable ones and mark them as assumptions.

## 4. Asking Questions

When essential information is missing, ask focused questions rather than inventing product requirements.

Rules for questioning:

- Ask about decisions only the user can make: product goals, brand direction, content priorities, audience specifics.
- Do not ask about things you can determine by inspecting the project.
- Batch related questions; do not interrogate one at a time.
- Offer concrete options when possible ("Should the primary action be X or Y?") rather than open-ended questions.
- Limit questions to what actually blocks design decisions. Everything else becomes a stated assumption.

## 5. Assumption Handling

Every assumption made during Define must be:

- Written down explicitly.
- Marked as an assumption, not a fact.
- Reversible — chosen so it can be corrected later without rework.

Never silently invent product requirements, user needs, or business goals.

## 6. Output: The Design Brief

Produce a design brief using the template at `assets/templates/design-brief.md`.

The brief must contain, at minimum:

- **Objective** — what is being designed and why.
- **Users** — who it is for and their context.
- **Primary goal** — the one thing that matters most.
- **Scope** — what is in and out.
- **Key interactions** — required actions and their feedback.
- **Constraints** — technical, design, and content limits.
- **Success criteria** — how we will know it worked.
- **Assumptions** — everything assumed rather than confirmed.

Keep the brief concise. It is a decision document, not an essay.

## 7. Stage Rules

1. Do not begin visual design decisions in this stage.
2. Do not begin writing implementation code in this stage.
3. Ground every requirement in evidence: user request, project inspection, or documented assumption.
4. If the request is contradictory or impossible within the constraints, say so and propose alternatives.
5. Prefer the user's explicit instructions over your own preferences — you are deciding how to execute, not what the product should be.

## 8. Completion Criteria

Define is complete when:

- The design brief has been produced.
- The primary goal is stated in one sentence.
- Scope boundaries are explicit.
- Required interactions and their feedback are listed.
- Constraints are documented.
- Success criteria exist (confirmed or assumed).
- All assumptions are explicitly marked.
- Essential unknowns have been resolved by questions or recorded as assumptions.

**Do not proceed to the Direct stage until the design brief is complete.**
