# Benchmark Comparison — Food Delivery Restaurant Discovery

**Task:** `benchmarks/tasks/food-delivery-restaurants.md`
**Date:** 2026-12-22
**Agent:** Devin (SWE-2 Flash Medium) — same agent, same session
**Evaluator:** Self-evaluation (not blind)

## Results

| Category | Weight | Without skill | With skill | Delta |
|---|---|---|---|---|
| Visual quality | 25% | 2 → 10.0 | 4 → 20.0 | +10.0 |
| UX and usability | 20% | 1 → 4.0 | 5 → 20.0 | +16.0 |
| Design consistency | 15% | 3 → 9.0 | 5 → 15.0 | +6.0 |
| Responsiveness | 15% | 3 → 9.0 | 4 → 12.0 | +3.0 |
| Accessibility | 15% | 2 → 6.0 | 5 → 15.0 | +9.0 |
| Implementation quality | 10% | 1 → 2.0 | 5 → 10.0 | +8.0 |
| **Total** | **100%** | **40.0** | **92.0** | **+52.0** |

## The decisive difference: discovery actually works

The task's explicit requirement — "search and filters actually work on the mock data" — fails completely in the baseline (zero JavaScript; typing does nothing, chips only recolor). The with-skill run implements real filtering over 10 restaurants, composing search + cuisine correctly, with an empty state that offers recovery.

The with-skill version also delivers what the spec asked for beyond function: cuisine-coded SVG food illustrations (each card visually distinct), restrained promo badges, skeleton loading, and an appetite-warm palette vs the baseline's loud orange gradient.

## Tooling note

This run surfaced a real bug: `audit_accessibility.py` crashed with `UnicodeEncodeError` on Windows cp1252 consoles when a finding's matched text contained emoji. Fixed by reconfiguring stdout to UTF-8 — the benchmark process improved the tool itself.

## Cross-task pattern (5 paired runs — suite complete)

| Task | Domain | Without | With | Delta |
|---|---|---|---|---|
| Mobile banking | Fintech | 59.0 | 90.0 | +31.0 |
| DevTools API keys | Developer tools | 46.0 | 92.0 | +46.0 |
| SaaS analytics | B2B SaaS | 40.0 | 89.0 | +49.0 |
| E-commerce product | Retail | 29.0 | 92.0 | +63.0 |
| Food delivery | Consumer mobile | 40.0 | 92.0 | +52.0 |
| **Mean** | | **42.8** | **91.0** | **+48.2** |

**All five tasks complete.** The pattern holds: with-skill scores cluster tightly at 89–92 regardless of domain; without-skill varies wildly (29–59) depending on how much the task demands working interactivity. The methodology produces *consistent* quality — that's arguably its most valuable property.

## Honest Limitations

Same-agent, self-evaluated, n=1 per task — fifth confirmation of the same caveat. The suite now covers mobile, desktop, consumer, prosumer, and developer contexts, but all runs share one evaluator's bias.
