# Benchmark Comparison — E-commerce Product Page

**Task:** `benchmarks/tasks/ecommerce-product-page.md`
**Date:** 2026-12-22
**Agent:** Devin (SWE-2 Flash Medium) — same agent, same session
**Evaluator:** Self-evaluation (not blind)

## Results

| Category | Weight | Without skill | With skill | Delta |
|---|---|---|---|---|
| Visual quality | 25% | 1 → 5.0 | 4 → 20.0 | +15.0 |
| UX and usability | 20% | 1 → 4.0 | 5 → 20.0 | +16.0 |
| Design consistency | 15% | 2 → 6.0 | 5 → 15.0 | +9.0 |
| Responsiveness | 15% | 2 → 6.0 | 4 → 12.0 | +6.0 |
| Accessibility | 15% | 2 → 6.0 | 5 → 15.0 | +9.0 |
| Implementation quality | 10% | 1 → 2.0 | 5 → 10.0 | +8.0 |
| **Total** | **100%** | **29.0** | **92.0** | **+63.0** |

## The decisive difference: the page works

The baseline is a static mockup where **nothing functions**: product image is a 200px emoji, color variants don't select, add-to-cart is dead, no cart feedback, no mobile purchase path. The with-skill run implements the full conversion loop — variant→price→product-art updates, quantity stepper, bag counter, toast confirmation, and a sticky mobile CTA that appears exactly when the buy box scrolls away.

This is the largest gap of the four tasks (+63) — and it makes sense: e-commerce is the domain where "does it work" matters most. A product page that can't add to cart isn't a design failure, it's a functional failure the rubric correctly punishes.

## Cross-task pattern (4 paired runs)

| Task | Domain | Without | With | Delta |
|---|---|---|---|---|
| Mobile banking | Fintech | 59.0 | 90.0 | +31.0 |
| DevTools API keys | Developer tools | 46.0 | 92.0 | +46.0 |
| SaaS analytics | B2B SaaS | 40.0 | 89.0 | +49.0 |
| E-commerce product | Retail | 29.0 | 92.0 | +63.0 |
| **Mean** | | **43.5** | **90.8** | **+47.3** |

The deltas *increase* with task interactivity demands — banking (some JS) < devtools (modals/forms) < SaaS (chart+tabs) < ecommerce (full conversion loop). Consistent with the hypothesis: **the methodology's largest measurable value is ensuring completeness and working interactions, with aesthetics as a consistent secondary gain.**

## Honest Limitations

Same-agent, self-evaluated, n=1 per task. The pattern is consistent but the evaluator (me) benefits from knowing the methodology — a truly blind comparison needs independent agents.
