# Pattern: Onboarding

## What It Is

The first-run experience that takes a new user from signup to first value — tooltips, checklists, welcome flows, or empty-state guidance.

## When to Use

- Products with a learning curve or setup requirements.
- When "first value" isn't obvious from the UI alone.
- After signup, before the user's first meaningful action.

## When NOT to Use

- Products where the interface is self-evident (simple tools).
- As a substitute for good UX — onboarding papers over confusion; fix the confusion first.
- Blocking flows that prevent product use — onboarding should accelerate, not gate.

## Types of Onboarding

| Type | Best for | Intrusiveness |
|---|---|---|
| **Welcome screen** | All products | One-time, skippable |
| **Product tour** (tooltips) | Feature discovery | Low — contextual hints |
| **Checklist** | Setup tasks ("Complete your profile") | Medium — persistent progress |
| **Setup wizard** | Products needing configuration | High — required steps |
| **Empty-state guidance** | Teaching by doing | Lowest — just-in-time |

## Anatomy — Checklist Pattern

- **Progress**: "3 of 5 steps complete" — visible momentum.
- **Items**: concrete actions with benefit framing ("Add your first project" not "Configure project").
- **Celebration**: completion moment — subtle, then dismiss.
- **Dismissible**: user can hide it; never re-nag.

## Behavior Rules

- **Time-to-value first**: get the user to one real outcome fast; everything else is secondary.
- **Skippable by default**: forced tours breed resentment. "Skip tour" always visible.
- **Contextual over global**: teach at the point of use, not in a front-loaded lecture.
- **Don't repeat**: completed steps stay complete; dismissed tours stay dismissed.
- **Mobile**: shorter flows, larger tap targets, fewer steps.

## States

- **First run**: full onboarding.
- **Returning incomplete**: resume where left off, don't restart.
- **Completed**: onboarding elements disappear; maybe a "What's new" for returning users later.
- **Skipped**: respect it — no re-prompts unless user asks.

## Measuring Success

Track activation: % of new users completing the key first action within the onboarding window. If users drop at a step, that step is the problem — fix it or cut it.

## Anti-Patterns

- 10-slide carousel tours nobody finishes.
- Blocking modals before the user sees any value.
- Tooltips on every element simultaneously.
- Onboarding that must be re-done after minor updates.
- Checklists with items users can't complete.

## Checklist

- [ ] Clear "first value" action defined.
- [ ] Onboarding is skippable and respects dismissal.
- [ ] Steps are concrete actions, not feature descriptions.
- [ ] Progress is visible for multi-step flows.
- [ ] Completed state persists.
- [ ] Mobile-appropriate length and targets.
- [ ] Drop-off points are measurable.
