# System Health & Governance

Keeping a design system alive: documentation discipline, change management, performance, and the alignment layer (vision, principles, process, voice) that sits above components.

## Documentation discipline

The #1 failure mode is docs drifting from code. Defenses:

- **Co-locate** component code, styles, and docs in one place — distance breeds divergence.
- **Markdown-first** — a `README.md` per component renders on GitHub for free; don't build a docs site before you need one.
- **Automate generation** when you do build a site — never maintain two codebases (docs + system) by hand.
- **Pre-commit hooks** can warn when code changes ship without doc updates.
- **Tests that check docs** when patterns are added/updated.

Outdated docs are worse than no docs — they send people down wrong paths confidently.

## Change management

- **Breaking changes** are inevitable; mishandled they're a crisis. Version releases (semver: major = breaking, minor = additive, patch = fixes) and publish release notes so adopters can plan.
- Prefer gradual deprecation paths over hard cuts — support old usage while migrating.
- Changes at the primitive/token layer propagate everywhere — treat them with extra care and communication.

## Performance

Design systems can silently tax every page:

- **Mobile-first**: >50% of mobile visitors abandon pages taking >3s; most mobile sites take >10s. Test on real devices, real networks.
- **Modular payloads**: a small cached core file (frequently-used primitives) + per-component modules loaded only when used. Don't ship the whole system to every page.
- **Critical CSS** for above-the-fold content; strip unused selectors.

## Testing strategy

Test the system, not the app — component-level unit, functional, visual-regression, and automated a11y tests give more confidence per effort than page tests that rot. See `component-architecture.md`.

## The alignment layer

Components are the visible part; these four elements keep the system coherent as it grows:

- **Vision statement** — the North Star: what the product/team is becoming and why. Grounds trade-off decisions ("clarity first, elegance if possible"). Write it as a 2–5-year description and check work against it.
- **Design principles** — explicit, shared standards that replace subjective taste in critiques. Principles should be few, memorable, and actually used in reviews — otherwise they're wall art. When principles conflict, return to them and rank.
- **Process** — a repeatable path (understand → explore → define → design → build → learn) with clear deliverables per stage. Each stage produces data that informs the next; predictability is the feature.
- **Voice & tone** — voice is the constant personality; tone shifts with situation. Build guidelines by auditing how the org actually sounds, define aspirational traits, set tonal priorities ("always provide clarity"), decide where humor/formality live, then keep them findable and maintained. Without them, voice emerges from habits instead of intent.

## Governance for agents

When DesignPilot builds or extends UI, it should behave like a system contributor: reuse existing tokens/components before creating new ones, document what it adds, and flag when a one-off is genuinely justified.
