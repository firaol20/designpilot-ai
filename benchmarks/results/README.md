# Benchmark Results

Recorded benchmark runs. Each result is a directory named `<task>-<date>-<condition>/` containing:

- `output/` — the generated interface (code + screenshots).
- `scores.md` — rubric scores with evaluator notes.
- `metadata.md` — agent, model version, skill version, date, conditions.

## Recorded Runs

| Run | Task | Condition | Score | Date |
|---|---|---|---|---|
| [mobile-banking-dashboard-2026-12-22-with-skill](mobile-banking-dashboard-2026-12-22-with-skill/) | Mobile banking dashboard | With skill | 85.0 / 100 | 2026-12-22 |
| [mobile-banking-dashboard-2026-12-22-without-skill](mobile-banking-dashboard-2026-12-22-without-skill/) | Mobile banking dashboard | Without skill | 59.0 / 100 | 2026-12-22 |

**Comparison:** see [comparison.md](comparison.md) — with-skill scored +26 points. Caveats: same-agent runs, self-evaluation, n=1 — directional evidence, not proof.

## Reporting Format

Results are summarized in the project README or release notes once enough runs exist to be meaningful. Individual runs are preserved for reproducibility.
