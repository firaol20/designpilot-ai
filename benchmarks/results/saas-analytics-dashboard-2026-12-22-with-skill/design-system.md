# Design System — Taskflow Analytics

## Design Thesis

B2B SaaS analytics lives in long desktop sessions next to code editors and docs. The direction is **quiet precision**: a warm-neutral canvas, one confident blue accent, restrained color reserved for semantic meaning (trend direction, status). Density is moderate-high — this is a tool, not a landing page. The interface should disappear so the data can speak.

## Identity & Aesthetic

- **Personality:** Calm, competent, trustworthy — an instrument panel for a team.
- **Anti-references:** purple gradients, glassmorphism, emoji, oversized hero-style spacing, chartjunk (3D effects, gratuitous gradients on data).
- **Distinctive move:** hairline grid structure, small-caps section labels, tabular numerals everywhere numbers appear — the "ledger" feel of a well-kept instrument.

## Typography

- **Family**: system sans throughout; `ui-monospace` reserved for IDs/timestamps if shown.
- **Scale** (15px base for density):

| Role | Size | Weight | Notes |
|---|---|---|---|
| Page title | 20px | 650 | |
| KPI value | 28px | 700 | tabular-nums, tight |
| Section label | 12px | 600 | uppercase, +0.06em, muted |
| Body/table | 13–14px | 400–500 | |
| Caption | 12px | 500 | muted |

## Color (light-first B2B)

| Token | Value | Role |
|---|---|---|
| bg-app | `#F7F8FA` | Canvas — cool neutral, not pure gray |
| bg-surface | `#FFFFFF` | Cards/panels |
| bg-hover | `#F1F3F6` | Row hover |
| border | `#E3E6EB` | Hairlines |
| text-primary | `#1B2430` | Warm near-black |
| text-secondary | `#5A6573` | Secondary |
| accent | `#2F5BEA` | Primary actions, active nav, links |
| accent-soft | `#EBF0FE` | Selected/active backgrounds |
| up | `#12805C` | Positive trend |
| down | `#C93A3A` | Negative trend |
| warn | `#B7791F` | At-risk status |

- Semantic colors strictly functional: green=up/healthy, red=down/critical, amber=at-risk.
- Accent rationed to interactive elements and active states.

## Spacing & Layout

- **Scale**: 4px base — 4, 8, 12, 16, 20, 24, 32.
- **Layout**: fixed left sidebar (240px) + fluid content; content max-width 1280px.
- **Cards**: 1px `border` on `bg-surface`, 8px radius — flat, no shadows except dropdowns.
- **KPI strip**: 4 equal cards, hairline-separated alternative considered; cards chosen for scanability.

## Component Language

- **KPI card**: label (small caps) → big tabular value → delta chip (▲/▼ + % with semantic color).
- **Chart**: pure SVG line/area chart with axis labels, gridlines at hairline color, current-period highlight; legend inline.
- **Activity feed**: avatar initials + action text + relative timestamp; icon per activity type (SVG).
- **Team status**: rows with status dot (green/amber/red), name, role, current task, workload bar.
- **Buttons**: 6px radius, accent-filled primary, ghost secondary.

## Motion Principles

- 150ms ease-out on hover/expand only; skeleton shimmer on simulated load; nothing decorative.

## Relationship to Existing System

None — greenfield benchmark. CSS custom properties in `:root`.
