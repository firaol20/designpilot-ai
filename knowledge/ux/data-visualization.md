# Data Visualization Principles

For dashboards, analytics screens, and anywhere data must be *understood* rather than just displayed. Visualization is a design material — it has purpose, ethics, and failure modes.

## Match the representation to the purpose

The same data serves different purposes with different encodings:

- **Instructions** (written steps, minimal graphics) → for users who need to *do* something fast, like turn-by-turn directions.
- **Visual/spatial representation** (maps, charts) → for users who need to *understand relationships* or explore — "what's on the way?" vs. "how do I get there?"

Before charting, ask what the user will *do* with the insight. A route list and a map are both "correct" — for different jobs.

## Three jobs visualization does

1. **Presentation for understanding** — make complex data digestible at a glance (the London Underground map sacrifices geographic accuracy for instant comprehensibility — that's the point).
2. **Explorative analysis** — reveal where relationships *might* exist (disease-cluster maps show spikes worth investigating; they don't explain causes).
3. **Confirmation analysis** — verify a hypothesis (plotting two variables to test whether they move together).

## Honesty rules

- **Axes and scales must not mislead**: truncated y-axes exaggerate differences; inconsistent scales across charts invite false comparison.
- **Show what matters, omit what doesn't** — but know that *omission is a choice*. "Lies, damned lies, and statistics" applies to charts too: selecting favorable data ranges is persuasion, not analysis.
- **Distinguish correlation from causation** in labels and captions — a spike map shows *where*, not *why*.
- Label units, time ranges, and data sources; a chart without provenance isn't credible.

## Practical rules for UI dashboards

- One chart, one question. If a visualization needs a paragraph to explain, redesign it.
- Prefer position/length encodings (bars, lines) over area/angle/pie — they compare more accurately.
- Keep gridlines quiet; let data carry contrast.
- Every chart needs a text equivalent — screen readers and quick scanners both need the takeaway stated in words.
- Empty and single-data-point states still need design ("Not enough data yet — check back after…").

## Ethics boundary

Persuasive visualization is legitimate when it serves the user's interest. It becomes manipulation when it hides what the user needs to decide well — the homeopathy-vs-placebo chart trick. When a stakeholder asks for a chart designed to make a point, include the comparison that makes the point honest.
