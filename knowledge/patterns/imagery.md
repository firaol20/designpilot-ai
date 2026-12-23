# Pattern: Imagery (Photos & Illustrations)

## Purpose

Real imagery is the most "real-world" element in a UI — it builds trust, tells stories, and carries emotional weight that shapes and icons can't.

## When to Use Photos

- Human contexts: teams, customers, testimonials, "real people using the product".
- Products where realism matters: ecommerce items, food, places, portfolios.
- Hero/marketing sections needing emotional pull.

## Photo Rules

- **Authentic over stock.** Clichéd "diverse team laughing at laptop" imagery reads as fake and erodes trust. Real people doing believable things — not exaggerated emotion.
- **High resolution only.** Never ship visibly soft/pixelated images; compress, don't downscale source quality.
- **Single focal point.** The viewer should know what to look at in under a second. Busy scenes dilute the message.
- **Text over photos needs an overlay** — gradient (best: darker where text sits, fading to clear) or solid tint. Keep enough of the photo visible; the overlay serves readability, not concealment. A primary-color tint unifies brand and photo.
- **Consistency across a set** — images should feel like one shoot: similar grading, palettes, or a subtle shared overlay/treatment. Skip heavy treatment where product accuracy matters (ecommerce).
- **Test aspect ratios** — an image must survive 1:1, 4:3, 16:9, 4:5 crops; choose images whose subject survives all of them.
- **Direct the eye** — a subject looking toward content pulls attention there; use gaze/leading lines deliberately.
- **Sell the outcome, not the object.** The strongest photo shows the benefit (family cooking together) not the product spec (a fork).
- **Licenses matter** — Unsplash/Pexels for free commercial use; flag anything else to the client before shipping.

## When to Use Illustrations

- Explaining abstract concepts text can't carry (onboarding, features, empty states, 404).
- Playful/approachable brands: consumer apps, education, kids, creative tools.
- Achievements, mascots, decorative warmth.

## Illustration Rules

- **Match personality** — illustrations skew playful; luxury, serious, or B2B-trust contexts usually want photography instead.
- **Never illustrate the actual product for sale** — buyers need to see exactly what they'll receive. Illustrations for marketing chrome only.
- **Don't shrink them** — detailed illustrations become noise below ~120px; use a simpler glyph or different asset at small sizes.
- **One style system** — pick an illustration pack/library and stay inside it (unDraw, Storyset, Open Peeps, Humaaans, etc.); mixed styles break the brand.
- **Color them to the palette** — illustrations should use product colors, not their default rainbow.

## Decision Quick-Guide

| Context | Photos | Illustrations |
|---|---|---|
| Product for sale | ✅ required | ❌ |
| Human/team/trust | ✅ | optional accent |
| Abstract feature explanation | ❌ | ✅ |
| Empty state / 404 | either works | ✅ warmer |
| Luxury/enterprise serious | ✅ | ❌ |
| Playful consumer brand | optional | ✅ |

## Checklist

- [ ] Every image has a job: inform, persuade, or direct attention — not just fill space.
- [ ] No watermarked, low-res, or off-topic imagery.
- [ ] Text-on-image contrast verified with overlay.
- [ ] Image set feels cohesive (grading/style/overlay).
- [ ] Product-accuracy contexts use real photos only.
- [ ] Licenses/attribution confirmed.
