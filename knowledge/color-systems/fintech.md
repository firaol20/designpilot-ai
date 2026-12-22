# Color System: Fintech / Banking

## Domain Context

Financial products trade on **trust, clarity, and calm**. Users are handling money — anxiety is the default emotion, and the design must reduce it. The palette should feel stable, institutional-but-modern, never playful or alarming.

## Palette Construction

### Light theme

| Token | Value | Role |
|---|---|---|
| `primary` | `#0F4C81` deep blue | Brand, primary actions, links |
| `primary-hover` | `#0A3A66` | Hover/active states |
| `accent` | `#00A3A3` teal | Positive highlights, charts secondary series |
| `surface` | `#FFFFFF` | Cards, panels |
| `bg` | `#F6F8FA` | App background — slightly cool gray |
| `text-primary` | `#1A2332` | Near-black, warm-tinted |
| `text-secondary` | `#5B6B7F` | Supporting text |
| `border` | `#E2E8F0` | Dividers, input borders |
| `success` | `#1E9E6A` | Money in, positive balances |
| `warning` | `#D97706` | Pending transactions, alerts |
| `error` | `#DC2626` | Failed payments, negative alerts |
| `info` | `#2563EB` | Informational notices |

### Dark theme

| Token | Value | Role |
|---|---|---|
| `primary` | `#4A9EFF` lighter blue | Maintains contrast on dark |
| `surface` | `#161B22` | Cards |
| `bg` | `#0D1117` | App background |
| `text-primary` | `#E6EDF3` | Primary text |
| `text-secondary` | `#8B9CB3` | Secondary text |
| semantics | shifted lighter | Same hues, ~15% lighter for contrast |

## Reasoning

- **Deep blue primary**: institutional trust (banks' historical color) without navy-corporate stiffness.
- **Teal accent**: modern fintech signal (N26, Revolut lineage) used sparingly — highlights and chart accents only.
- **Cool-tinted neutrals**: `#F6F8FA`-family backgrounds feel technical and clean; pure white feels clinical.
- **Semantic colors muted**: financial alerts must inform, not scream. Avoid pure `#FF0000`.

## Usage Rules

- **Green = money in / positive, red = money out / negative** — consistently, everywhere. Never invert.
- Red for *negative amounts* is optional reinforcement — always pair with sign (+/−) and label; color alone fails accessibility.
- Primary blue reserved for primary actions and brand — not decorative fills.
- Charts: primary blue first series, teal second, then neutral grays — avoid rainbow palettes for financial data.
- Never use green/red purely decoratively; their semantic weight must stay intact.

## Contrast Verification

| Pair | Ratio | Status |
|---|---|---|
| `text-primary` on `bg` | ~14:1 | ✅ AAA |
| `text-secondary` on `bg` | ~5.5:1 | ✅ AA |
| `primary` on `surface` | ~8:1 | ✅ AA |
| `error` on `surface` | ~4.8:1 | ✅ AA |

*(Verify with `scripts/validate_tokens.py` when implementing — these values are starting points.)*

## When NOT to Use

- Playful consumer fintech (budgeting apps for teens) — lighten formality, add warmth.
- Crypto/trading platforms — can tolerate higher-energy palettes but must keep semantic clarity.
- Healthcare/insurance adjacent — borrow the calm, adjust hues toward teal/green.

## Checklist

- [ ] Money direction colors consistent (green in / red out).
- [ ] Sign + label always accompany colored amounts.
- [ ] Primary color reserved for actions/brand.
- [ ] Dark theme independently contrast-verified.
- [ ] Charts use restrained series colors.
