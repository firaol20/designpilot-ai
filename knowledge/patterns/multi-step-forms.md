# Pattern: Multi-Step Forms (Wizard)

## What It Is

A form split across sequential steps, used when a single long form would overwhelm users or when later steps depend on earlier answers.

## When to Use

- Long forms (5+ fields groups) where completion rate matters.
- Flows with conditional branches (answers determine later steps).
- Onboarding/setup processes with distinct phases.
- Checkout and account creation.

## When NOT to Use

- Short forms (1–3 groups) — a single page with clear sections is faster.
- When users need to reference earlier answers constantly — wizards hide context.
- When steps aren't truly sequential — use a single page with sections instead.

## Anatomy

- **Progress indicator**: step labels or "Step 2 of 5" — always show where the user is and how much remains.
- **Step content**: one concept per step; related fields grouped.
- **Navigation**: Back (secondary) + Continue/Next (primary); final step = Submit.
- **Summary/review** (optional but valuable): before final submit, show what was entered.

## Progress Indicators

| Type | Best for |
|---|---|
| **Numbered steps** | Sequential flows where order matters (checkout) |
| **Progress bar** | Indeterminate-length or less rigid flows |
| **Named steps** | When step names carry meaning (plan → details → confirm) |
| **Dots** | Minimal flows (≤5 steps) on mobile |

Mark completed steps as revisitable — let users go back and edit without losing data.

## Behavior Rules

- **Validate per step**: don't let users advance with invalid current-step data; don't validate future steps yet.
- **Preserve everything**: all entered data persists when navigating back/forward.
- **Allow exit**: "Save and exit" or clear progress-saving for long flows; warn before abandoning.
- **Conditional steps**: show/hide based on answers; update progress count accordingly.
- **Mobile**: one step per screen; progress at top; primary action thumb-reachable at bottom.

## States

- **Step transition**: subtle forward motion (slide/fade) — direction communicates progress.
- **Submitting**: final step shows progress; prevent double-submit; disable navigation during submit.
- **Error on submit**: return to the step containing the error, highlight the field, keep other steps' data.
- **Success**: confirmation screen or redirect with clear next step.

## Accessibility

- Steps announced to screen readers: "Step 2 of 5: Shipping address".
- Focus moves to the step heading on transition.
- Progress indicator has `aria-current="step"` on active step.
- Form fields keep labels associated across step changes.

## Example: Account Setup

```
① Account → ② Profile → ③ Preferences → ④ Review → ✓ Done
```

- Step 1: email + password (validate strength inline).
- Step 2: name, avatar (optional fields marked).
- Step 3: theme, units, notifications (toggles — instant apply).
- Step 4: summary with "Edit" links jumping to each step.
- Done: welcome screen with primary next action.

## Checklist

- [ ] Progress always visible with current position.
- [ ] One concept per step.
- [ ] Per-step validation only.
- [ ] Back navigation preserves data.
- [ ] Completed steps revisitable.
- [ ] Final review step for consequential flows.
- [ ] Exit path exists for long flows.
- [ ] Mobile: single step per screen, thumb-reachable actions.
