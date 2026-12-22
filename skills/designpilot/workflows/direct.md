# Direct — Visual Direction Workflow

## Purpose

Direct is the third stage of the DesignPilot methodology.

Its purpose is to establish a coherent visual direction — the design thesis that every subsequent decision must serve — before any interface structure or code is produced.

The guiding principle is:

**Every visual decision must be traceable to the product, its users, and the design brief.**

This stage prevents two failure modes: generic AI-generated aesthetics, and inconsistency that emerges when components are styled in isolation.

## 1. When to Use This Stage

Run Direct after Define, before Design.

For small changes within an existing design system, Direct collapses into a short check: confirm the change is consistent with the existing direction rather than inventing a new one.

For new products, new brands, or redesigns, run the full stage.

## 2. Inputs

- The completed design brief from the Define stage.
- Discovery findings: existing tokens, components, typography, and conventions.
- Platform and stack files relevant to the target.

When an existing design system exists, it constrains your choices. Extend it rather than replace it, unless the brief explicitly calls for a redesign.

## 3. Decision Areas

Make a deliberate decision in each area below. Each decision must be justified against the brief — "it looks nice" is not a justification.

### 3.1 Visual Identity and Aesthetic

Define the overall character of the interface:

- Personality: e.g., trustworthy and calm, energetic and bold, minimal and precise, playful and warm.
- Density: spacious and airy vs. compact and information-rich.
- Formality: corporate, editorial, utilitarian, expressive.

The identity must fit the product category and audience. A financial dashboard and a children's game should not share an aesthetic.

### 3.2 Typography

- Typeface selection: one family with weight contrast, or a deliberate pairing.
- Type scale: consistent ratio-based sizing (e.g., 1.25 or 1.333) for headings, body, captions.
- Line height and measure: readable line lengths (roughly 45–75 characters for body text).
- Weight usage: establish which weights carry which roles.

Load `references/visual-design.md` for typography systems and `references/design-foundations.md` for hierarchy principles.

### 3.3 Color

- Palette structure: primary, secondary, neutral scale, semantic colors (success, warning, error, info).
- Color roles: which color is the action color, which is reserved for meaning.
- Contrast: every text/background pair must meet accessibility requirements — see `references/accessibility.md`.
- Dark mode: decide whether and how the palette inverts, not just mechanically.

Load `references/visual-design.md` for color theory and palette construction.

### 3.4 Spacing and Layout

- Spacing scale: a consistent set of spacing values (e.g., 4px or 8px base) used everywhere.
- Layout approach: grid, flex, contained width, full-bleed — justified by content type.
- Border radius and borders: consistent corner treatment.
- Elevation: when shadows are used and what they communicate.

Load `references/design-foundations.md` and `references/responsive-design.md`.

### 3.5 Component Language

- How buttons, inputs, cards, and navigation should look and feel.
- Interaction appearance: hover, focus, active, disabled states.
- Iconography style if icons are used.

This should extend the project's existing component conventions where they exist.

### 3.6 Motion Direction

- Whether the interface uses motion at all, and how much.
- General character: snappy and functional vs. smooth and expressive.
- Duration and easing principles.

Load `references/interaction-motion.md`.

## 4. Avoiding Generic Design

Explicitly avoid defaulting to recognizable AI-generated patterns unless the brief calls for them:

- Purple/indigo gradient everything.
- Inter or system-default typography with no personality.
- Cards nested inside cards inside cards.
- Centered hero + three feature cards + footer on every page.
- Drop shadows on every element.
- Meaningless decorative blobs, grids, or gradients.

Generic is not a style choice — it is the absence of one. If a familiar pattern genuinely fits the product, use it deliberately and be able to explain why.

## 5. Output: Visual Direction Spec

Produce the direction spec using the template at `assets/templates/design-system.md`.

It must document:

- The design thesis: one paragraph explaining the visual direction and why it fits.
- Identity and aesthetic.
- Typography decisions.
- Color palette with roles and contrast notes.
- Spacing scale and layout rules.
- Component language.
- Motion principles.
- How this extends or relates to any existing design system.

Every value chosen must be recorded so later stages can reference it instead of improvising.

## 6. Stage Rules

1. Make decisions, not suggestions — commit to a direction.
2. Every decision must cite the brief or discovery evidence that justifies it.
3. Do not write implementation code in this stage.
4. Do not modify existing files in this stage.
5. If the project has an existing design system, document how the new direction relates to it.
6. Prefer extending existing tokens and conventions over introducing parallel systems.

## 7. Completion Criteria

Direct is complete when:

- A design thesis exists and is justified.
- All six decision areas have been addressed.
- Color choices have contrast verification notes.
- Typography has a defined scale and roles.
- Spacing has a defined scale.
- The direction spec is written to a file using the template.
- Every decision is traceable to the brief.

**Do not proceed to the Design stage until the visual direction is established.**
