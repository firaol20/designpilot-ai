# Color System: Healthcare

## Domain Context

Healthcare interfaces serve anxious patients, stressed clinicians, and accessibility-dependent users (older adults, low vision, cognitive load). The palette must be **calm, trustworthy, and exceptionally legible** — clarity is a safety feature, not aesthetics.

## Palette Construction

### Light theme (primary — healthcare skews light for readability)

| Token | Value | Role |
|---|---|---|
| `primary` | `#0E7C7B` teal-green | Trust, calm, clinical-but-warm |
| `primary-hover` | `#0B6665` | Interactive states |
| `accent` | `#3B82C4` calm blue | Secondary actions, informational links |
| `surface` | `#FFFFFF` | Cards, content panels |
| `bg` | `#F4F7F7` | App background — faint cool green-gray |
| `text-primary` | `#1C2B2A` | Deep blue-green black — warm, not harsh |
| `text-secondary` | `#51615F` | Supporting text |
| `border` | `#D8E2E1` | Dividers, input borders |
| `success` | `#2E7D4F` | Healthy/normal results — muted green |
| `warning` | `#B45309` | Abnormal-but-not-critical values |
| `error` | `#B91C1C` | Critical values, errors — deep red |
| `info` | `#0369A1` | Informational notices |

### Dark theme

| Token | Value | Role |
|---|---|---|
| `primary` | `#5BC0BE` lighter teal | Contrast on dark |
| `surface` | `#1A2423` | Panels |
| `bg` | `#121A19` | Background |
| `text-primary` | `#E8F0EF` | Primary text |
| semantics | ~15% lighter variants | Same hues |

## Reasoning

- **Teal-green primary**: clinical cleanliness (blue/green = medical) without the coldness of pure blue; warmer than typical healthcare blue.
- **Calm accent blue**: secondary actions stay informational, never competing with primary.
- **Green-gray neutrals**: `#F4F7F7` feels sterile-clean without hospital fluorescent coldness.
- **Semantic restraint**: medical "abnormal" flags use amber/red but muted — alarming brights cause anxiety without adding information.

## Critical: Medical Color Semantics

- **Never use red/green alone** for critical values — colorblindness is common; pair with text ("High", "Low", "Normal") and/or icons.
- **Critical values**: highest visual priority — larger, bolder, positioned prominently, not buried in tables.
- **Trend indicators**: arrows + color + text ("↑ rising").
- **Lab result ranges**: visual range indicators (in-range green band on a scale) must also have numeric/text equivalents.

## Usage Rules

- **Calm over alarming**: interfaces for patients should reduce anxiety — avoid aggressive reds, flashing elements, alarming layouts.
- **Large touch targets**: minimum 48dp; many users are older or have motor impairments.
- **High contrast default**: don't ship low-contrast "elegant" grays — every text pair verified AA minimum, AAA preferred for medical values.
- **Plain language**: color supports meaning; labels carry it.

## Contrast Verification

| Pair | Ratio | Status |
|---|---|---|
| `text-primary` on `bg` | ~13:1 | ✅ AAA |
| `text-secondary` on `bg` | ~5.8:1 | ✅ AA |
| `primary` on `surface` | ~5.2:1 | ✅ AA |
| `error` on `surface` | ~6.5:1 | ✅ AA |

## When NOT to Use

- Consumer wellness apps (fitness, meditation) — can be warmer/more energetic.
- Veterinary or dental with playful branding — adjust hue, keep legibility principles.
- Health-adjacent but non-clinical (insurance portals) — borrow calm, allow more brand expression.

## Checklist

- [ ] All medical values have text + icon alongside color.
- [ ] Critical values visually dominant.
- [ ] Contrast verified at AA minimum, AAA for key data.
- [ ] Touch targets ≥48dp.
- [ ] No alarming brights for routine information.
- [ ] Dark theme independently verified.
- [ ] Range/normal indicators have non-color equivalents.
