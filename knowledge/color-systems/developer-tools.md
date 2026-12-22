# Color System: Developer Tools

## Domain Context

Developer tools (IDEs, dashboards, CLI-adjacent UIs, monitoring) are **dark-first, dense, and long-session**. Users stare at them for hours — comfort, contrast stability, and information density matter more than marketing flash. Syntax highlighting and semantic color-coding are functional, not decorative.

## Palette Construction

### Dark theme (primary)

| Token | Value | Role |
|---|---|---|
| `bg-app` | `#0D1117` | Deepest background (GitHub-dark lineage) |
| `bg-surface` | `#161B22` | Panels, cards, elevated surfaces |
| `bg-raised` | `#1C2129` | Hover states, dropdowns, popovers |
| `border` | `#30363D` | Subtle dividers |
| `border-strong` | `#444C56` | Emphasized borders, focused inputs |
| `text-primary` | `#E6EDF3` | Primary text |
| `text-secondary` | `#8B949E` | Secondary/muted text |
| `text-link` | `#4493F8` | Links, interactive accents |
| `accent` | `#1F6FEB` | Primary actions, selection |
| `success` | `#3FB950` | Passing, healthy, positive diffs |
| `warning` | `#D29922` | Caution, deprecations |
| `error` | `#F85149` | Failures, errors, negative diffs |
| `info` | `#58A6FF` | Informational, log info level |

### Light theme (secondary)

| Token | Value | Role |
|---|---|---|
| `bg-app` | `#FFFFFF` | White canvas |
| `bg-surface` | `#F6F8FA` | Panels, subtle fills |
| `border` | `#D0D7DE` | Dividers |
| `text-primary` | `#1F2328` | Primary text |
| `text-secondary` | `#656D76` | Secondary text |
| `accent` | `#0969DA` | Primary actions |
| semantics | GitHub-light equivalents | Same semantic mapping |

## Reasoning

- **GitHub-dark base** (`#0D1117` family): the de-facto developer-tool dark palette — familiar, proven for long sessions, excellent contrast.
- **Semantic colors are functional**: green/red for diffs and status are *meaning*, not decoration — users parse logs and diffs by color instantly.
- **Text hierarchy via opacity**: `#E6EDF3` → `#8B949E` → `#6E7681` gives three readable levels without hue shifts.
- **Borders over shadows**: developer tools favor crisp 1px borders (`#30363D`) — shadows feel heavy at high density.

## Usage Rules

- **Syntax/log colors are sacred**: syntax highlighting palettes (e.g., One Dark, GitHub) are chosen for token-type discrimination — never recolor them with the UI palette.
- **Diff colors**: green = additions, red = deletions, universally. Never invert or restyle.
- **Status colors**: healthy/success green, degraded/warning amber, down/error red — consistent across dashboards, monitors, CI.
- **Accent restraint**: `#1F6FEB` blue is for interactive/primary only — links, buttons, selection. Not decorative fills.
- **Density colors**: raised surfaces for hover/active, not for decoration — elevation communicates interactivity.

## Contrast Verification

| Pair | Ratio | Status |
|---|---|---|
| `text-primary` on `bg-app` | ~15:1 | ✅ AAA |
| `text-secondary` on `bg-app` | ~6:1 | ✅ AA |
| `text-link` on `bg-app` | ~5:1 | ✅ AA |
| `success` on `bg-surface` | ~7:1 | ✅ AA |
| `warning` on `bg-surface` | ~7:1 | ✅ AA |
| `error` on `bg-surface` | ~5.5:1 | ✅ AA |

## When NOT to Use

- Consumer-facing products — the dark-first aesthetic reads "technical" and can feel cold for general audiences.
- Accessibility-critical public tools — always ship the light theme as an equal citizen.
- Creative/design tools — they may want more expressive palettes; borrow the density principles, not the colors.

## Checklist

- [ ] Dark theme is primary and fully designed (not an afterthought invert).
- [ ] Semantic colors reserved for meaning (status, diffs, logs).
- [ ] Syntax highlighting palette separate from UI palette.
- [ ] Borders preferred over shadows at high density.
- [ ] Three-level text hierarchy (primary/secondary/muted).
- [ ] Light theme independently contrast-verified.
