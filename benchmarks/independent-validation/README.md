# Independent Benchmark Validation

Our benchmark results are self-evaluated — same agent produced both runs and scored them. That's a real methodological weakness we state openly in `benchmarks/README.md`. This directory contains everything needed for a **third party to reproduce or challenge** the results.

## What We Need From You

An independent run of **one task, both conditions**, scored by the rubric — ideally by a different agent/model than ours, or at minimum by a human following the protocol blind.

## Protocol

### 1. Pick a task

We recommend `benchmarks/tasks/food-delivery-restaurants.md` — it produced the widest baseline spread and has the most functional requirements (search + filters + empty state), making it the most discriminating test.

Any of the 5 tasks works; the suite README explains selection criteria.

### 2. Run WITHOUT the skill

- Give your agent **only the task file** — do not mention DesignPilot, design systems, or methodology.
- Prompt: *"Build this. Output a single self-contained HTML file."*
- Save as `output/index.html` in a fresh directory.

### 3. Run WITH the skill

- Install the skill (`python scripts/install.py`) or point the agent at `skills/designpilot/SKILL.md`.
- Give it **the same task file**, same prompt.
- Save output the same way.

### 4. Score both

- Use `benchmarks/evaluation/rubric.md` — 5 dimensions, 20 points each, 100 total.
- **Score blind if possible**: have someone else score, or score both files before looking at ours.
- Run `python skills/designpilot/scripts/audit_accessibility.py <output-dir>` on both.

### 5. Compare

Record scores in a file like `benchmarks/results/INDEPENDENT-<task>-<date>.md` with:

```markdown
## Independent Validation — <task>
- Agent/model used:
- Date:
- Without-skill score: /100 (per-dimension breakdown)
- With-skill score: /100 (per-dimension breakdown)
- Delta:
- A11y scan results (both):
- Notable differences observed:
- Does our published result replicate? (yes/no/partial — explain)
```

## What Would Strengthen vs. Challenge Us

- **Strengthens:** independent delta in the +30 to +60 range → methodology generalizes.
- **Challenges:** delta near zero or negative → our self-scoring was inflated; we'd rather know.
- **Either way it's useful** — a falsifiable claim is what separates this from prompt-collection marketing.

## Existing Results for Comparison

| Task | Our without | Our with | Our delta |
|---|---|---|---|
| mobile-banking-dashboard | 59 | 90 | +31 |
| devtool-api-keys | 46 | 92 | +46 |
| saas-analytics-dashboard | 40 | 89 | +49 |
| ecommerce-product-page | 29 | 92 | +63 |
| food-delivery-restaurants | 40 | 92 | +52 |

## Submit

Open a PR adding your results file, or open an issue with your scores. Attribution welcome — independent validators are credited in `benchmarks/results/README.md`.
