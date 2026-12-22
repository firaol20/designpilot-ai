# Verify — Audit and Improve Workflow

## Purpose

Verify is the sixth stage of the DesignPilot methodology.

Its purpose is to evaluate the actual rendered implementation — not the code's intentions — identify problems, fix them, and report the result honestly.

The guiding principle is:

**Evidence over assumption. A design is verified only when the rendered interface has been inspected.**

This stage distinguishes DesignPilot from agents that declare victory when the code compiles.

## 1. When to Use This Stage

Verify is mandatory after every Implement stage.

It can also run standalone as an audit: Discover (scoped) → Verify, producing an audit report without changing code unless fixes are requested.

## 2. Inputs

- The implemented interface.
- The design brief, direction spec, and interface plan — these are the acceptance criteria.
- The rendered result: browser preview, screenshots, or running app.

## 3. Verification Tiers

Classify every check by how it can be verified:

### Tier 1 — Automatically verifiable

- Contrast ratios (compute from actual color values).
- Presence of alt text, labels, semantic elements.
- Keyboard navigability and focus visibility.
- Responsive breakpoints actually applying.
- Touch target sizes.
- Reduced-motion support.

Tools: `scripts/audit_accessibility.py`, `scripts/validate_tokens.py`, browser devtools, project linters.

### Tier 2 — Visually verifiable

Requires inspecting the rendered interface:

- Visual hierarchy: does the eye land in the right order?
- Alignment, spacing consistency, visual balance.
- Typography rendering: scale, line height, truncation.
- Color usage: consistency, semantic correctness.
- Layout at each breakpoint.
- Loading, empty, and error states actually appearing.

Tools: browser preview tools, screenshots at multiple viewport sizes.

### Tier 3 — Requires human judgment

Cannot be fully verified by an agent:

- Whether the aesthetic is genuinely distinctive vs. generic.
- Whether the tone fits the brand.
- Whether the experience "feels right."

Report these as judgment items for the user to assess.

## 4. Audit Checklist

Evaluate the rendered interface against each category:

### Visual quality

- Clear hierarchy and focal point.
- Consistent spacing, alignment, and radii.
- Intentional color use; no improvised values.
- Typography scale applied correctly.

### UX and usability

- Primary goal is achievable without confusion.
- Navigation is understandable.
- Feedback exists for every action.
- Empty, loading, and error states work.

### Consistency

- Matches the direction spec and existing design system.
- No one-off styles that break the system.

### Responsiveness

- Layout works at mobile, tablet, and desktop sizes.
- No horizontal scroll, clipping, or overlap.
- Touch targets are adequate on mobile.

### Accessibility

- Contrast meets requirements.
- Keyboard navigation works with visible focus.
- Semantic structure and labels present.
- Reduced motion respected.

### Implementation quality

- No console errors.
- No layout shift or broken states.
- Performance is reasonable.

Load `references/accessibility.md`, `references/responsive-design.md`, and `references/design-foundations.md` as needed for criteria details.

## 5. The Improvement Loop

1. **Inspect** — render the interface and examine it at relevant viewport sizes.
2. **Identify** — list concrete problems, each tied to a checklist category and severity.
3. **Fix** — correct problems, respecting project conventions and the plan.
4. **Re-inspect** — verify the fix in the rendered result, not just in code.
5. **Repeat** — until no fixable problems remain or remaining items need human judgment.

Rules for the loop:

- Fix real problems; do not churn on preferences.
- Never claim a fix works without re-inspecting.
- Distinguish "verified fixed" from "attempted fix."
- If a problem stems from the plan rather than the implementation, return to the Design stage.

## 6. Output: Audit Report

Produce a report using the template at `assets/templates/audit-report.md`.

The report must contain:

- **Scope** — what was audited.
- **Method** — what was inspected and how (viewports, tools).
- **Findings** — problems found, by severity, each with evidence.
- **Fixes applied** — what was changed and verified.
- **Remaining issues** — unresolved problems and why.
- **Human judgment items** — things requiring the user's assessment.
- **Verdict** — honest overall assessment.

## 7. Stage Rules

1. Never claim visual verification without actually rendering and inspecting.
2. Report problems honestly, including ones you introduced.
3. Do not hide failures or soften severity.
4. Do not modify code during a read-only audit unless fixes were requested.
5. A clean audit report is a valid outcome — do not invent problems.

## 8. Completion Criteria

Verify is complete when:

- The rendered interface has been inspected at relevant sizes.
- Every checklist category has been evaluated.
- All fixable problems have been fixed and re-verified.
- The audit report has been produced.
- Verified facts are distinguished from assumptions and judgment items.

**DesignPilot's work is complete only when verification is complete and honestly reported.**
