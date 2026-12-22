# Benchmark Comparison — SaaS Analytics Dashboard

**Task:** `benchmarks/tasks/saas-analytics-dashboard.md`
**Date:** 2026-12-22
**Agent:** Devin (SWE-2 Flash Medium) — same agent, same session
**Evaluator:** Self-evaluation (not blind)

## Results

| Category | Weight | Without skill | With skill | Delta |
|---|---|---|---|---|
| Visual quality | 25% | 2 → 10.0 | 4 → 20.0 | +10.0 |
| UX and usability | 20% | 2 → 8.0 | 5 → 20.0 | +12.0 |
| Design consistency | 15% | 2 → 6.0 | 5 → 15.0 | +9.0 |
| Responsiveness | 15% | 2 → 6.0 | 4 → 12.0 | +6.0 |
| Accessibility | 15% | 2 → 6.0 | 4 → 12.0 | +6.0 |
| Implementation quality | 10% | 2 → 4.0 | 5 → 10.0 | +6.0 |
| **Total** | **100%** | **40.0** | **89.0** | **+49.0** |

## The decisive difference: the chart exists

The baseline's "Completion Trend" panel is a placeholder div — the dashboard's core requirement is unmet. The with-skill run has a real SVG chart with axes, gridlines, labels, legend, and period switching that updates all data. This isn't a taste difference; it's the difference between a dashboard and a wireframe.

## Cross-task pattern (3 paired runs)

| Task | Without | With | Delta |
|---|---|---|---|
| Mobile banking dashboard | 59.0 | 90.0 | +31.0 |
| DevTools API keys | 46.0 | 92.0 | +46.0 |
| SaaS analytics dashboard | 40.0 | 89.0 | +49.0 |
| **Mean** | **48.3** | **90.3** | **+42.0** |

The gap is *widest* on the task with the most functional complexity (charts, switching data) — consistent with the hypothesis that the methodology's value is in completeness and verification, not just aesthetics.

## A methodological finding worth noting

The baseline's heuristic a11y scan was **clean (0/0)** — because it's static HTML with no interactive elements. Automated checks alone cannot detect "the chart is missing." This validates the benchmark's reliance on human/domain review in addition to scripts, and it's documented honestly in the baseline's audit report.

## Honest Limitations

Unchanged: same-agent, self-evaluated, n=1 per task. The consistency across three domains is encouraging but all runs share the same evaluator bias.
