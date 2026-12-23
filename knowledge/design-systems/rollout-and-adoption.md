# Rollout & Adoption

How a design system (or any new pattern/standard) actually gets used. The best system fails if teams route around it — adoption is a design problem too.

## Two rollout strategies

- **Large-scale redesign** — build the fuller system first (primitives → components → layouts → flows), then roll out. Produces a coherent system but delays value and risks biasing the system to one product's needs.
- **Incremental rollout** — ship pieces as they're ready. Less disruptive, value lands sooner, but there's no launch moment — you must manufacture attention through many small touchpoints.

## Pilot projects (for the redesign path)

Pick a real product area as the proving ground — rebuilding a real feature beats an imaginary product because it surfaces real constraints. Good pilot candidates share these attributes:

1. **Common components** — many pieces reusable elsewhere.
2. **Common patterns** — flows/patterns that recur across products.
3. **High-value elements** — even uncommon pieces with outsized business value.
4. **Technical feasibility** — doesn't require a massive refactor.
5. **Available champion** — someone who'll evangelize and contribute.
6. **Right-sized scope** — achievable in weeks, not quarters.
7. **Technical independence** — clear start/end, decoupled from legacy.
8. **Marketing potential** — visible enough to generate excitement.

Caveat: a system built inside one product's silo inherits that product's biases — budget time to generalize afterward.

## Sandbox over slideshow

People adopt what they can touch. A sandbox environment where designers/devs prototype with the real system (mirroring production constraints) demonstrates value through hands-on use — far better than decks. Pair it with tutorials and the *why* behind decisions.

## Incremental rollout tactics

Without a launch, create many touchpoints:

- **Start with the smallest painful layer.** GitHub began with utility classes (spacing/typography primitives) because hand-written CSS was the biggest pain — no component refactor needed, value landed immediately, and it tested the foundation before larger pieces.
- **Fix findability early.** If the docs site buries styles behind navigation layers, people ping a human as "style guide search." Flat navigation + contextual search is a feature, not polish.
- **Show, don't tell** — refactor the most-copied old patterns so the new way is the path of least resistance.
- **Respond fast** — support channels (chat, office hours) turn skeptics into champions; slow answers kill momentum.
- **Lower the contribution barrier** — encouraging review of first-time contributors matters; a deflating first experience ends participation.

## Documentation is the product

"If it's not documented, it doesn't exist." Prioritize:

- Document **as you write code** — fresh context makes it cheap; retrofitting creates documentation debt.
- **Search and navigation** in docs are adoption features — audit them with real findability tests.
- Re-evaluate doc quality over time; systems outgrow their documentation.
- Make reporting inaccuracies easy.

## Post-launch: keep measuring adoption

Run qualitative feedback sessions a few months in — with contributors, early-adopting engineers, and product managers separately. Each group reveals different holes (docs written for designers don't serve engineers; PMs need scope-impact clarity). Contributors become champions — collaboration is the long-term adoption engine.

## Anti-pattern: duplication as versioning

When a component needs a breaking change, don't fork it (`Tabs2` deprecated `Tabs` — and without migration guidance, nobody upgraded). Version the system, publish release notes, let adopters upgrade deliberately. Duplication is a maintenance nightmare that looks like caution.
