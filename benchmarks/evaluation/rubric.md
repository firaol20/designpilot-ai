# Evaluation Rubric

Scores are assigned to rendered output — screenshots and interaction, not code inspection alone. Use `benchmarks/README.md` protocol for runs.

## Categories and Weights

| Category | Weight | What to evaluate |
|---|---|---|
| Visual quality | 25% | Hierarchy, typography, color use, spacing, alignment, distinctive identity vs generic defaults |
| UX and usability | 20% | Goal clarity, navigation, feedback, states (loading/empty/error), task efficiency |
| Design consistency | 15% | Token usage, repeated patterns, spacing/type/color coherence |
| Responsiveness | 15% | Behavior across viewport sizes, touch targets, no overflow or breakage |
| Accessibility | 15% | Contrast, keyboard access, semantics, labels, focus visibility, reduced motion |
| Implementation quality | 10% | Working code, no console errors, performance, clean structure |

**Total: 100%**

## Scoring

Each category scored 0–5:

- **0** — absent or broken
- **1** — major problems
- **2** — partial, significant gaps
- **3** — acceptable with notable issues
- **4** — good, minor issues
- **5** — excellent, no meaningful issues

Category score = (rating / 5) × weight. Total = sum of category scores (max 100).

## Evaluation Rules

- Score rendered output at multiple viewport sizes where relevant.
- Blind evaluation where possible — evaluators shouldn't know which output used the skill.
- Multiple evaluators preferred; report inter-rater agreement.
- Automated checks (contrast, a11y linters) can inform but not replace visual scoring.
- These weights are a proposed rubric, not an objective universal measure — refine them as benchmark data accumulates.
