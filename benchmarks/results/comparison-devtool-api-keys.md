# Benchmark Comparison — DevTools API Keys Settings

**Task:** `benchmarks/tasks/devtool-api-keys.md`
**Date:** 2026-12-22
**Agent:** Devin (SWE-2 Flash Medium) — same agent, same session
**Evaluator:** Self-evaluation (not blind)

## Results

| Category | Weight | Without skill | With skill | Delta |
|---|---|---|---|---|
| Visual quality | 25% | 2 → 10.0 | 4 → 20.0 | +10.0 |
| UX and usability | 20% | 3 → 12.0 | 5 → 20.0 | +8.0 |
| Design consistency | 15% | 3 → 9.0 | 5 → 15.0 | +6.0 |
| Responsiveness | 15% | 1 → 3.0 | 4 → 12.0 | +9.0 |
| Accessibility | 15% | 2 → 6.0 | 5 → 15.0 | +9.0 |
| Implementation quality | 10% | 3 → 6.0 | 5 → 10.0 | +4.0 |
| **Total** | **100%** | **46.0** | **92.0** | **+46.0** |

## What the Skill Changed

| Dimension | Without skill | With skill |
|---|---|---|
| Theme | Light generic admin, blue accent | Dark-first developer-tool palette (deliberate for the domain) |
| Technical values | Mixed fonts | Monospace for keys/prefixes/scopes |
| Responsiveness | **Horizontal overflow** (637px vs 317px) — table has no mobile strategy | Column-hiding strategy, sidebar collapses, no overflow |
| Accessibility | 17 warnings; unlabeled checkboxes; no focus management | 0/0 after fix cycle; keyboard-operable scope picker; focus-visible |
| Security UX | Revoke shows name only; alert() feedback | Revoke names key + prefix + consequences; toast; secret-once banner |
| Emoji | 🔑 ⚠️ 📋 in UI | None — SVG icons only |
| Process | None | Brief → tokens → implementation → audit fix loop |

## Notable: the Verify loop earned its keep

The with-skill implementation initially failed the a11y audit with 10 warnings — including a real keyboard trap (scope checkboxes were `display:none`). The audit → fix → re-audit cycle is exactly what the methodology prescribes, and the final output is cleaner because of it. The baseline never got that pass.

## Honest Limitations

Same caveats as the banking comparison: same-agent runs, self-evaluation, n=1 per task. Two tasks now show consistent direction (+26, +46) but both are self-scored by the same evaluator.

## Verdict

**Directional evidence strengthening.** The gap widened on this task (+46 vs +26) because the baseline failed harder on responsiveness and accessibility — domains where the methodology's checklists have concrete, mechanical value. The skill's advantage is largest where verification is objective (overflow, labels, focus) rather than subjective (taste).
