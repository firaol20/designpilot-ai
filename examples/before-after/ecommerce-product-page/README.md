# Before / After — E-commerce Product Page

A real paired benchmark run: the same task ("product detail page for headphones") executed twice — once without guidance, once with the full DesignPilot methodology. Scores: **29 → 92** (+63 points, the largest gap in the suite).

- **Before:** `before.html` — direct implementation, no methodology
- **After:** `after.html` — full DesignPilot run (brief → direction → tokens → implementation → audit)
- **Source runs:** `benchmarks/results/ecommerce-product-page-2026-12-22-{without,with}-skill/` — includes design brief, design system spec, and audit reports

## The Task

> Create a product detail page for an e-commerce store selling headphones. Include product images, pricing, size/color variants, add-to-cart, reviews summary, and related products.

## Before — What Was Wrong

Opening `before.html` reveals a page that *looks* like a product page but can't function as one:

| Problem | Evidence |
|---|---|
| **The product is an emoji** | A 200px 🎧 glyph is the entire product image — the most important visual on the page |
| **Nothing works** | Zero JavaScript: color variants don't select, quantity doesn't constrain, "Add to Cart" is a dead button |
| **No mobile buy path** | No sticky CTA — on a phone, purchase requires scrolling back up |
| **Emoji everywhere** | 🛒❤️✨💬🛍️ in headings, ✅ in features, 🎧🔊🎵🔋 as related-product "images" |
| **No trust signals** | No shipping, returns, or warranty information anywhere |
| **Thin reviews** | 2 generic reviews, no rating distribution, no verified-buyer context |
| **Generic template** | Arial, red-on-gray, stock card shadows — no brand identity |

**Audit result:** 0 errors / 2 warnings from heuristic scan — but the real failures (dead controls, emoji product, missing functionality) require domain judgment the scanner can't provide. Score: **29/100**.

## Discovery Findings (what the methodology caught)

The Define stage established what the baseline violated:

- **Primary goal is conversion** — every element must serve "get the shopper to tap Add to bag"
- **Mobile-first** — most traffic arrives on phones; sticky purchase path is non-negotiable
- **Variants must update the product** — color choice is a decision, not decoration
- **Trust is a feature** — shipping/returns/warranty reduce purchase anxiety
- **Anti-references** — emoji imagery, generic red CTAs, and template cards were explicitly ruled out in the direction spec

## After — What Changed

`after.html` implements the full loop the baseline lacked:

| Area | Before | After |
|---|---|---|
| Product visual | 200px emoji | CSS/SVG headphone illustration that **recolors per variant** |
| Variants | Dead color dots | 4 swatches that update product art, price ($349→$369), compare-at, and installments |
| Cart | Dead button | Quantity stepper → bag counter badge → "Added" button state → toast with variant+qty |
| Mobile purchase | Scroll-dependent | Sticky bottom CTA appears when buy box scrolls away (IntersectionObserver) |
| Trust | Absent | Shipping/returns/warranty icon row |
| Reviews | 2 flat reviews | 4.8 rating + distribution bars + 3 verified-buyer excerpts |
| Visual identity | Generic red/gray | Warm cream/espresso/copper "premium audio" direction |
| A11y | 2 warnings, dead controls | 0/0 scan, aria-pressed swatches, live-region toast, 44px+ targets |

**Audit result:** 0 errors / 0 warnings; all interactions verified in browser. Score: **92/100**.

## Measured Improvement

| Rubric category | Before | After | Delta |
|---|---|---|---|
| Visual quality (25%) | 1 → 5.0 | 4 → 20.0 | +15.0 |
| UX & usability (20%) | 1 → 4.0 | 5 → 20.0 | +16.0 |
| Design consistency (15%) | 2 → 6.0 | 5 → 15.0 | +9.0 |
| Responsiveness (15%) | 2 → 6.0 | 4 → 12.0 | +6.0 |
| Accessibility (15%) | 2 → 6.0 | 5 → 15.0 | +9.0 |
| Implementation quality (10%) | 1 → 2.0 | 5 → 10.0 | +8.0 |
| **Total** | **29.0** | **92.0** | **+63.0** |

## Why the Gap Was Largest Here

E-commerce is the domain where **function = design**. A product page that can't add to cart isn't a visual problem — it's a broken product. The methodology's Define stage forced the question "what must work?" before any pixels were drawn, and the Verify stage confirmed every interaction end-to-end. Baselines don't fail aesthetics first; they fail *completeness* — and this task made that failure maximally visible.

## Try It

Open `before.html` and `after.html` side by side in a browser at mobile width (~390px). The difference isn't subtle — one is a picture of a store, the other is a store.

*Honest caveat: both outputs were produced and scored by the same agent. See `benchmarks/results/comparison-ecommerce-product.md` for full methodology and limitations.*
