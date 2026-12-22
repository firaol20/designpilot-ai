# Design Brief — E-commerce Product Page

> Benchmark task: *"Create a product detail page for an e-commerce store selling headphones."*
> Condition: **with DesignPilot skill**.

## Objective

Product detail page for "Aurora Audio", a fictional headphone store. Product: "Aurora One" over-ear headphones. Must include images, pricing, variants (color), add-to-cart, reviews summary, related products.

## Users

- **Primary user:** Mobile shopper comparing headphones — often on transit/wifi, price-sensitive, needs confidence signals (reviews, warranty, shipping).
- **Context of use:** Mobile-first, likely arriving from search/social; decision window is short.
- **User goal:** Decide whether to buy — price, variants, and social proof must be scannable in seconds.

## Primary Goal

Convert: get the shopper to tap "Add to bag". Every element serves confidence or reduces friction.

## Scope

**In scope:** Product gallery (CSS-built visuals acceptable), price + compare-at, color variant selector, quantity, add-to-cart with feedback, trust signals (shipping/returns/warranty), reviews summary + excerpts, related products row, sticky mobile CTA.

**Out of scope:** Real cart page, checkout, inventory logic, image uploads.

## Key Interactions

| Action | Trigger | Feedback |
|---|---|---|
| Select color | Variant swatch tap | Gallery + price context update |
| Change quantity | Stepper | Count updates |
| Add to bag | CTA tap | Button state + toast/bag count |
| Read reviews | Tap reviews link | Scroll to reviews section |

## Information Priority

1. What it is + price (hero zone)
2. Variant choice (color)
3. Add to bag (conversion action)
4. Trust (shipping/returns)
5. Social proof (reviews)
6. Related products (cross-sell)

## Constraints

- Mobile-first; single-file HTML/CSS/JS.
- Mock product data; product imagery via CSS/SVG illustration.
- Sticky CTA must not obscure content.

## Success Criteria

- [ ] Price + primary CTA visible without scroll on 390px
- [ ] Color variants update visual selection state
- [ ] Add-to-cart gives immediate feedback
- [ ] Reviews summary builds trust (stars + count + excerpts)
- [ ] Sticky mobile CTA functional and non-obtrusive
- [ ] No horizontal overflow; images don't shift layout
- [ ] AA contrast; touch targets ≥44px; semantic HTML

## Assumptions

- Store brand "Aurora Audio" is fictional.
- One product with 3–4 color variants, 3 price points acceptable via variants if needed.
- Reviews are mock excerpts with realistic distribution.
