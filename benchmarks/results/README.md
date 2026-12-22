# Benchmark Results

Recorded benchmark runs. Each result is a directory named `<task>-<date>-<condition>/` containing:

- `output/` — the generated interface (code + screenshots).
- `scores.md` — rubric scores with evaluator notes.
- `metadata.md` — agent, model version, skill version, date, conditions.

## Recorded Runs

| Run | Task | Condition | Score | Date |
|---|---|---|---|---|
| [mobile-banking-dashboard-2026-12-22-with-skill](mobile-banking-dashboard-2026-12-22-with-skill/) | Mobile banking dashboard | With skill | 90.0 / 100 | 2026-12-22 |
| [mobile-banking-dashboard-2026-12-22-without-skill](mobile-banking-dashboard-2026-12-22-without-skill/) | Mobile banking dashboard | Without skill | 59.0 / 100 | 2026-12-22 |
| [devtool-api-keys-2026-12-22-with-skill](devtool-api-keys-2026-12-22-with-skill/) | DevTools API keys settings | With skill | 92.0 / 100 | 2026-12-22 |
| [devtool-api-keys-2026-12-22-without-skill](devtool-api-keys-2026-12-22-without-skill/) | DevTools API keys settings | Without skill | 46.0 / 100 | 2026-12-22 |
| [saas-analytics-dashboard-2026-12-22-with-skill](saas-analytics-dashboard-2026-12-22-with-skill/) | SaaS analytics dashboard | With skill | 89.0 / 100 | 2026-12-22 |
| [saas-analytics-dashboard-2026-12-22-without-skill](saas-analytics-dashboard-2026-12-22-without-skill/) | SaaS analytics dashboard | Without skill | 40.0 / 100 | 2026-12-22 |
| [ecommerce-product-page-2026-12-22-with-skill](ecommerce-product-page-2026-12-22-with-skill/) | E-commerce product page | With skill | 92.0 / 100 | 2026-12-22 |
| [ecommerce-product-page-2026-12-22-without-skill](ecommerce-product-page-2026-12-22-without-skill/) | E-commerce product page | Without skill | 29.0 / 100 | 2026-12-22 |
| [food-delivery-restaurants-2026-12-22-with-skill](food-delivery-restaurants-2026-12-22-with-skill/) | Food delivery discovery | With skill | 92.0 / 100 | 2026-12-22 |
| [food-delivery-restaurants-2026-12-22-without-skill](food-delivery-restaurants-2026-12-22-without-skill/) | Food delivery discovery | Without skill | 40.0 / 100 | 2026-12-22 |

**Comparisons:** [banking](comparison.md) (+31) · [devtools](comparison-devtool-api-keys.md) (+46) · [saas](comparison-saas-analytics.md) (+49) · [ecommerce](comparison-ecommerce-product.md) (+63) · [food delivery](comparison-food-delivery.md) (+52). **Suite complete: 5 paired runs, mean delta +48.2 pts.** With-skill scores cluster at 89–92 across all domains; without-skill varies 29–59. Caveats: same-agent, self-evaluation — directional evidence, not proof.

## Reporting Format

Results are summarized in the project README or release notes once enough runs exist to be meaningful. Individual runs are preserved for reproducibility.
