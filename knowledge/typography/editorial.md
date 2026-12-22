# Typography: Editorial

## What It Is

Typography techniques for content-driven, reading-focused interfaces — articles, blogs, documentation, news, marketing pages. Where the text IS the product.

## When to Use

- Long-form reading experiences: articles, docs, books, newsletters.
- Marketing pages where brand voice carries through type.
- Anywhere readability and rhythm of prose matter more than UI density.

## When NOT to Use

- Dense data interfaces — editorial techniques (drop caps, columns) fight scanning.
- Short-task UIs where users don't read — hierarchy and clarity beat expression.

## Core Techniques

### Measure (line length)

- Optimal: **45–75 characters** per line for body text.
- Too narrow (<40ch): reading rhythm breaks, eye jumps lines constantly.
- Too wide (>90ch): eye loses the return sweep — the #1 readability failure.
- Fix with `max-width` on text containers: ~65ch is the sweet spot.

### Line height

- Body prose: **1.5–1.7** — more generous than UI text.
- Long-form: err toward 1.6–1.7 for reduced eye fatigue.
- Headings: tighter (1.1–1.3) — they should feel solid, not float.

### Type pairing for editorial

- **Serif body + sans headings**: classic editorial (Source Serif + Inter, Merriweather + system sans).
- **Single serif throughout**: literary, traditional (Georgia, Charter, Spectral).
- **Serif display + sans body**: modern magazine (Playfair Display + Source Sans).
- **Sans throughout**: clean tech-editorial (works when the content is technical).

Serifs aid sustained reading; sans-serifs aid scanning. Match to content.

### Hierarchy in prose

- **Deck/standfirst**: one-sentence summary under headline, larger than body.
- **Section headings**: clear size steps, generous top margin (space above heading > space below).
- **Pull quotes**: 1–2 per article max; larger size, accent color or rule, breaks visual monotony.
- **Drop caps**: first-letter styling for article openings — decorative, use sparingly (long articles only).

### Small caps and accents

- Small caps for bylines, kickers, eyebrow labels — `font-variant: small-caps` or dedicated font.
- Italics for emphasis and titles of works; don't italicize whole paragraphs.

## Readability Rules

- **Justified text**: avoid full justification without hyphenation — rivers of whitespace look bad.
- **Widows/orphans**: prevent single-word last lines where CSS allows (`text-wrap: balance` for headings).
- **Paragraph spacing**: either first-line indent OR space-between — not both.
- **Contrast for reading**: body text should exceed minimums — aim 7:1+ for long sessions.

## Responsive Typography

- Base 18–20px for article body on mobile (larger than UI's 16px — reading needs more).
- `clamp()` for headings: scale down on small screens but keep hierarchy.
- Images within prose: constrained width, captions styled distinctly.
- Drop caps and pull quotes may simplify/hide on very small screens.

## Dark Mode Reading

- Pure white text on pure black causes halation (glow effect) — use off-white (#E8E6E3) on dark gray (#1A1A1A).
- Slightly increase line-height in dark mode.
- Reduce pure-black backgrounds; very dark gray reads better for long sessions.

## Checklist

- [ ] Line length 45–75ch for body.
- [ ] Line-height 1.5–1.7 for prose.
- [ ] Typeface pairing deliberate (serif/sans rationale).
- [ ] Heading spacing: more space above than below.
- [ ] Pull quotes/drop caps used sparingly.
- [ ] Body ≥18px on mobile for reading.
- [ ] Dark mode uses off-white on dark gray.
- [ ] Contrast exceeds minimums for sustained reading.
