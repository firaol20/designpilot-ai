# Pattern: Visual Hierarchy & Perception

## Purpose

Control what the eye lands on first, second, third — so the interface communicates importance without users thinking about it.

## When to Use

Every screen. Hierarchy is not optional; the question is only whether it's deliberate or accidental.

## The Levers (Gestalt Principles)

Users don't read interfaces linearly — their visual system groups and ranks automatically. Use these levers consciously:

| Lever | Effect | Application |
|---|---|---|
| **Size** | Bigger reads as more important | Primary CTA largest; hero metrics largest numbers |
| **Color** | Saturated/bold colors pull focus; light colors recede | ONE accent color for the key action; neutrals for everything else |
| **Position** | Top-left first in LTR reading order; top beats bottom | Primary content upper-left/top; secondary below/right |
| **Proximity** | Close elements read as a group | Related controls cluster; unrelated ones separate clearly |
| **Alignment** | Aligned elements read as related | Grid-aligned layouts feel ordered; deliberate misalignment draws attention (use sparingly) |
| **Common region** | Enclosed areas read as one group | Cards, panels, grouped form sections |
| **Figure-ground** | Foreground pops, background recedes | Light/neutral backgrounds; content elevated above them |

## Critical Rules

- **If everything stands out, nothing does.** Reserve saturated color for the one or two things that must be found instantly. When every element is bold/colored, hierarchy collapses.
- **Backgrounds stay quiet.** Bold imagery or saturated color as a page background competes with foreground content — if you must use a strong background, isolate content in a high-contrast container or overlay.
- **Reading order is cultural.** LTR assumptions (top-left priority) don't hold for RTL locales — mirror layout logic for Arabic/Hebrew audiences.
- **Symmetry reads as calm; asymmetry reads as dynamic.** Breaking symmetry is a statement — make it intentional, not accidental.
- **Hierarchy ≠ decoration.** Size/color choices must map to actual importance — if the least important element is biggest, the hierarchy lies to the user.

## Checklist

- [ ] Squint test: blur the screen mentally — do the 2–3 most important things still dominate?
- [ ] One clear primary action per view, visually dominant.
- [ ] Accent color rationed — appears only where action/importance lives.
- [ ] Related items grouped by proximity; sections bounded by region.
- [ ] Background never competes with foreground content.
