# Design System — Orbit Sprint Board

## Design Thesis

The board is a **control surface**, not a dashboard — it should feel like instrument panel glass: dark canvas, hairline structure, color rationed to meaning. Columns are lanes; cards are cargo. Density is high but breathing room exists between cards. The dark-first choice comes from `platforms/web.md` guidance for developer tools: long-session, focus-adjacent contexts favor dark surfaces.

## Identity & Aesthetic

- **Personality:** Precise, calm, technical — mission control for a sprint.
- **Anti-references:** light-theme SaaS default, purple gradients, emoji, rounded-everything consumer styling, shadow-heavy cards.
- **Distinctive move:** columns have colored status dots (gray/blue/green) that echo the semantic system; cards are flat with hairline borders — depth comes from surface layering (canvas → surface → raised), not shadows.

## Tokens (Tailwind v4 `@theme`)

```css
--color-canvas:  #0F1216   /* page */
--color-surface: #171B22   /* header, cards base */
--color-raised:  #1E242E   /* task cards */
--color-border:  #2A3140   /* hairlines */
--color-ink:     #E6EAF0   /* primary text */
--color-ink-soft:#9AA4B2   /* secondary */
--color-ink-faint:#6B7484  /* meta/IDs */
--color-accent:  #6E8BFF   /* in-progress, links, progress */
--color-up:      #3FB950   /* done */
--color-warn:    #D29922   /* high priority */
--color-down:    #F85149   /* urgent */
```

- **Elevation = surface steps**, not box-shadows (one exception: none needed at all here).
- **Semantic colors functional only**: accent=in-progress/interactive, green=done/healthy, amber=high, red=urgent. Priority badges use tinted backgrounds (`bg-down/15`) for hierarchy without loudness.

## Typography

- System sans throughout; `font-mono` reserved for task IDs (`ORB-101`).
- Sizes: column headers 13px bold uppercase tracked; card titles 13.5px semibold; meta 10.5–11.5px.
- Tabular figures on progress percentage.

## Component Language

- **TaskCard**: ID (mono, faint) + priority badge top row; title; label chips + avatar bottom row.
- **BoardColumn**: status dot + uppercase title + count pill; dashed empty state.
- **Avatar**: deterministic member color, initials, `title`/`aria-label`.
- **Header**: logo mark + sprint name/goal + progress bar (`role="progressbar"` with aria values) + member stack.

## Responsive

- Columns are fixed-width (288px) in a horizontal scroll container — board metaphor preserved on narrow screens rather than awkward stacking.
- Header wraps gracefully (`flex-wrap`).

## Motion

- Minimal: `transition-colors` on card hover, progress bar `transition-all`. No animations — instrument panels don't dance.

## Relationship to Existing System

None — greenfield example. Tokens live in `src/index.css` `@theme` (Tailwind v4 CSS-first config — no `tailwind.config.js` needed).
