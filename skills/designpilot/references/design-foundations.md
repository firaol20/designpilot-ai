# Design Foundations

Fundamental principles of visual organization. Load this file when making decisions about hierarchy, spacing, alignment, grouping, or consistency.

## 1. Visual Hierarchy

Hierarchy tells the eye where to look first, second, and third. It is created through:

- **Size** — larger elements attract attention first.
- **Weight** — bold text and heavier strokes read as more important.
- **Color and contrast** — high contrast draws the eye; muted tones recede.
- **Position** — top-left and center carry more weight in most reading cultures; primary actions conventionally sit where users expect them.
- **Whitespace** — space around an element isolates and elevates it.
- **Uniqueness** — an element that differs from its surroundings stands out.

Rules:

- Every screen must have one clear primary focal point tied to the user's goal.
- Hierarchy should be scannable: a user should grasp the page's structure in under two seconds.
- Do not make everything bold, large, or colorful — emphasis only works when most things are not emphasized.

## 2. Gestalt Principles

The mind organizes visual elements into groups automatically:

- **Proximity** — elements close together are perceived as related. Use spacing to show grouping; inconsistent proximity creates accidental groupings.
- **Similarity** — elements that look alike are perceived as belonging together. Reuse styles for the same kind of thing.
- **Closure** — the mind completes incomplete shapes. Useful in icon design; dangerous when borders are missing.
- **Continuity** — the eye follows lines and flows. Align elements to create clean sight-lines.
- **Figure/ground** — elements separate into foreground and background. Overlapping transparency without clear layering causes confusion.
- **Common region** — elements inside a boundary (card, section) are perceived as a group.

Apply Gestalt deliberately: spacing is the cheapest grouping tool, and misused proximity is the most common layout bug.

## 3. Spacing and Proportion

- Use a **spacing scale** — a fixed set of values (e.g., 4, 8, 12, 16, 24, 32, 48, 64px) — not arbitrary values.
- Related items sit closer than unrelated items (proximity encodes relationship).
- Whitespace is not empty space; it is a structural element that creates breathing room and focus.
- **Proportion**: larger elements should relate to smaller ones by consistent ratios. A heading at 2.5× body size reads intentional; 2.7× reads accidental.
- Density is a design choice: match it to the task. Data-dense tools can be compact; marketing and onboarding surfaces need air.

## 4. Alignment

- Align elements to shared edges or axes. Every misalignment should be intentional.
- Pick an alignment strategy per layout (left, center, right) and apply it consistently.
- Optical alignment beats mathematical alignment: a play icon or an icon with asymmetric shapes often needs 1–2px manual adjustment to *look* centered.
- Avoid centering long text blocks — left-aligned text is faster to scan for most languages.

## 5. Consistency

Consistency is what makes an interface feel like one product:

- Same kind of thing → same style, everywhere.
- Same action → same label and placement conventions.
- Spacing, radii, colors, and typography come from the same scale.
- Consistency does not mean uniformity — variations should be systematic (e.g., card sizes in a grid), not random.

Inconsistency is the strongest signal of low craft. When in doubt, repeat the existing pattern.

## 6. Visual Rhythm

Rhythm is the repetition of visual elements that creates flow:

- Repeating card grids, section spacing, and type rhythms create predictability.
- Break rhythm deliberately at key moments (a full-width image, a callout) to re-engage attention.
- Monotony (everything identical) and chaos (everything different) are both failures; aim for patterned variation.

## 7. Balance

- **Symmetrical balance** feels stable and formal — appropriate for corporate and conservative products.
- **Asymmetrical balance** feels dynamic — heavier elements on one side offset by multiple lighter elements on the other.
- Balance does not mean symmetry. A visually heavy image on the left can be balanced by a text column with strong typography on the right.

## 8. Common Anti-Patterns

- Everything competing for attention (no hierarchy).
- Centered everything (walls of centered text).
- Nested containers (box inside box inside box).
- Inconsistent spacing that "almost" repeats.
- Decorative elements that carry no information.
- Important actions hidden or visually weak.
- Color used decoratively rather than semantically.

## Quick Checklist

- [ ] One clear focal point per view.
- [ ] Spacing comes from a scale; related items are closer.
- [ ] Alignment is consistent and intentional.
- [ ] Same-kind elements look the same.
- [ ] The eye flows in the order the task requires.
