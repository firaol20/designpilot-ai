# Design System — Deploybase API Keys

## Design Thesis

Developer tools are **dark-first, dense, and long-session**. This direction uses the GitHub-dark lineage palette: deep blue-black surfaces, crisp hairline borders over shadows, monospace for technical values, and semantic colors reserved strictly for meaning (status, scopes). The interface should feel like a precision instrument — a developer should trust it with credentials.

## Identity & Aesthetic

- **Personality:** Precise, technical, trustworthy — security tooling must feel rigorous.
- **Density:** High — developers expect information density; whitespace serves grouping, not decoration.
- **Anti-references:** consumer-app rounded cards, purple gradients, emoji, marketing-style whitespace, light-theme-first.

## Typography

- **Family**: system stack for UI; `ui-monospace, "Cascadia Code", Consolas, monospace` for keys, prefixes, dates.
- **Scale** (compact): UI 13–14px base; table 13px; headings 15–18px; page title 20px.
- **Roles**: page title 20px/600; section labels 12px/600 uppercase; body 14px; table cells 13px; mono values 13px.

## Color (dark-first)

From `knowledge/color-systems/developer-tools.md`:

| Token | Value | Role |
|---|---|---|
| bg-app | `#0D1117` | Page background |
| bg-surface | `#161B22` | Panels, table, modals |
| bg-raised | `#1C2129` | Hover, dropdowns |
| border | `#30363D` | Hairlines |
| border-strong | `#444C56` | Focused inputs |
| text-primary | `#E6EDF3` | Primary text |
| text-secondary | `#8B949E` | Secondary/muted |
| accent | `#1F6FEB` | Primary actions, links, selection |
| success | `#3FB950` | Active/healthy status |
| warning | `#D29922` | Expiring, caution |
| error | `#F85149` | Revoked, destructive, errors |

- **Status colors functional only**: green=active, red=revoked, amber=expiring — never decorative.
- **Scope badges**: neutral surface + colored left border or dot per scope type.
- **Contrast**: all pairs verified ≥4.5:1 (text-primary on bg-app ≈ 15:1).

## Spacing & Layout

- **Scale**: 4px base — 4, 8, 12, 16, 20, 24, 32px.
- **Layout**: max-width 1100px centered; left sidebar nav (icon+label, collapsible look) + main content area; page header with title + primary action.
- **Radius**: 6px — subtle, technical.
- **Elevation**: borders for separation; shadow only on modal overlay.

## Component Language

- **Table**: full-width, hairline row borders, sticky header, mono for technical columns, row hover `bg-raised`, status pill badges.
- **Buttons**: accent-filled primary ("New API key"), subtle secondary, red-tinted destructive.
- **Modal**: centered `bg-surface` panel over dimmed scrim; monospace secret display with copy button; warning banner "shown once".
- **Confirm dialog**: destructive variant naming the exact key prefix.
- **Inputs**: dark surface, `border-strong` on focus, mono for key-name field optional.

## Motion Principles

- Minimal: 120–150ms fades for modal/dropdown; no decorative animation. Function over feel.

## Relationship to Existing System

None — greenfield benchmark. Tokens in `:root` custom properties; light theme via `[data-theme="light"]` override block.
