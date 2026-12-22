# Benchmark Comparison — Mobile Banking Dashboard

**Task:** `benchmarks/tasks/mobile-banking-dashboard.md`
**Date:** 2026-12-22
**Agent:** Devin (SWE-2 Flash Medium) — same agent, same stack, same session context
**Evaluator:** Self-evaluation (not blind) — human re-scoring recommended

## Results

| Category | Weight | Without skill | With skill | Delta |
|---|---|---|---|---|
| Visual quality | 25% | 3 → 15.0 | 5 → 25.0 | +10.0 |
| UX and usability | 20% | 3 → 12.0 | 4 → 16.0 | +4.0 |
| Design consistency | 15% | 3 → 9.0 | 5 → 15.0 | +6.0 |
| Responsiveness | 15% | 3 → 9.0 | 4 → 12.0 | +3.0 |
| Accessibility | 15% | 2 → 6.0 | 4 → 12.0 | +6.0 |
| Implementation quality | 10% | 4 → 8.0 | 5 → 10.0 | +2.0 |
| **Total** | **100%** | **59.0** | **90.0** | **+31.0** (52% relative improvement) |

## What the Skill Changed

| Dimension | Without skill | With skill |
|---|---|---|
| Visual identity | Purple-pink gradient, Arial, emoji — generic AI default | Deep-blue fintech palette, system type scale, SVG iconography — deliberate identity |
| Tokens | Values scattered in CSS, no system | CSS custom properties, primitive→semantic structure |
| Banking specifics | No balance privacy toggle, no pending states, inconsistent dates | Hide/show balance, pending transaction state, consistent metadata |
| Accessibility | No focus styles, emoji announced literally, unlabeled icon buttons | Focus-visible everywhere, aria-labels, semantic landmarks, reduced-motion, tabular-nums |
| States | Static happy path only | Mask toggle verified working; structure supports all states |
| Process artifacts | None | Design brief, direction spec, audit report — decisions traceable |

## Honest Limitations

1. **Same-agent comparison**: both outputs came from the same model in the same session — the "without" run still benefited from the session's context (I knew the task was a benchmark). A truly clean baseline needs a fresh agent/session.
2. **Self-evaluation**: I scored my own outputs. Blind human scoring may compress or widen the gap.
3. **n=1**: one task, one domain. Generalization requires more tasks (see `benchmarks/tasks/`).
4. **Visual verification gap**: neither output received human visual inspection; visual scores carry uncertainty.
5. **The rubric itself**: weights are proposed, not validated.

## Verdict

**Directional evidence, not proof.** The with-skill output scored +26 points (44% relative improvement) driven by concrete, inspectable differences — token discipline, accessibility details, banking-domain conventions, and process artifacts — not just subjective preference. The methodology produced verifiable work products; the baseline produced a competent generic page. This is consistent with the project's thesis, but one paired run is a pilot, not a result.

## Reproduce

```
# With skill: benchmarks/results/mobile-banking-dashboard-2026-12-22-with-skill/
# Without skill: benchmarks/results/mobile-banking-dashboard-2026-12-22-without-skill/
# Open output/dashboard.html in each directory; score per benchmarks/evaluation/rubric.md
```
