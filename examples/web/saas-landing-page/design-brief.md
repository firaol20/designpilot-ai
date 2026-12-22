# Design Brief — Meridian Landing Page

## Objective

Design and build the marketing landing page for Meridian, a product-analytics SaaS targeting mid-size product teams. The page must explain the product, establish credibility, and convert visitors to a free trial.

## Users

- **Primary user:** Product manager or growth lead at a 50–500 person company, evaluating analytics tools.
- **Context of use:** Desktop research during a work block; arrives via search, comparison article, or colleague link. Skeptical of marketing claims — wants proof.
- **User goal:** Decide within ~90 seconds whether Meridian is worth a trial.

## Primary Goal

Communicate what Meridian does and why it's different, then convert to "Start free trial" — one primary action repeated at decision points.

## Scope

**In scope:** Hero, problem/solution, features (3), social proof, pricing teaser, final CTA, footer, responsive layout, basic interactions.

**Out of scope:** Full pricing page, docs, login, actual analytics product UI, animations beyond subtle transitions.

## Key Interactions

| Action | Trigger | Feedback |
|---|---|---|
| Start trial | CTA buttons | Anchor to pricing/signup section |
| See features | Nav/hero secondary | Scroll to features |
| FAQ expand | Click question | Accordion open/close |

## Information Priority

1. What Meridian is (hero headline + subhead)
2. Why it's different (3 concrete features with proof points)
3. Credibility (customer logos/metrics)
4. Price anchor + trial CTA

## Constraints

- **Technical:** Single-file HTML/CSS/vanilla JS; system fonts + one display serif via font stack; no external dependencies.
- **Design:** Must NOT look like a generic SaaS template — the category's visual clichés are the enemy.
- **Content:** Fictional but plausible product, customers, metrics.

## Success Criteria

- [ ] Value proposition understandable in <10 seconds
- [ ] One clear primary action per viewport
- [ ] Distinctive identity — not recognizable as "AI-generated SaaS template"
- [ ] Mobile: readable, tappable, no horizontal scroll
- [ ] Accessibility: contrast AA, keyboard navigable, semantic structure

## Assumptions

- Brand name "Meridian" and product details are fictional placeholders.
- No real customer logos — use stylized wordmarks.
- Single-page only; no additional routes.
