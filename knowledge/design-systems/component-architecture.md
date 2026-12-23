# Component Architecture & Inventory

How to structure the component layer of a design system — taxonomy, reusability criteria, documentation anatomy, and the primitives/components distinction.

## The taxonomy

Component libraries organize into four levels (naming varies — atoms/molecules/organisms is Atomic Design; elements/components/regions/layouts is equally common):

| Level | Contains | Example |
|---|---|---|
| **Elements (atoms)** | Small, single-function pieces | Button, icon, input, badge |
| **Components (molecules)** | Assemblies of elements | Search form (input + button + icon), card |
| **Regions (organisms)** | Areas of the UI | Sidebar nav, dashboard header, data table |
| **Layouts** | How regions compose a page | Header + sidebar + content + footer |

Everything is technically a component — the levels exist to reason about complexity and reuse, not as rigid dogma. Match the granularity to the project.

## Primitives vs. components

- **Primitives** — the foundational visual atoms: specific colors, fonts, spacings, radii. Changing a primitive echoes through every component and shifts the whole brand's feel.
- **Components** — views composed of primitives (and smaller components) with minimal logic mapped to state.

This distinction matters when theming or rebranding: swap primitive values, keep component structure — same classes, same behavior, different look. It's also why design tokens exist (see `references/design-systems.md`).

## Reusability criteria

A component earns system membership only if it's:

- **Modular** — self-contained, no hidden dependencies on page context.
- **Composable** — combines with others to create new patterns.
- **Generic** — handles multiple use cases, not one screen's quirks.
- **Flexible** — tweakable/extensible within the system's rules (variants, slots — not arbitrary overrides).

Too specific → users route around it with one-offs. Too flexible → prop explosion and inconsistency. The sweet spot is variants over parameters.

## Documentation anatomy

Every documented component needs at minimum: **name, description, live example, and code**. Richer systems add states matrix, usage guidance (when to use / when not), accessibility notes, and release history.

The critical rule: **if it's not documented, it doesn't exist.** Undocumented patterns get duplicated as custom code. And documentation must stay co-located with code — separate doc sites drift out of date almost immediately. Document as you build, not after.

## Testing the system, not the app

Page-level tests rot quickly. Instead, heavily test the system itself:

- **Unit** — functions/logic behave as expected.
- **Functional** — component fixtures run in a headless browser through simulated interactions.
- **Visual regression** — screenshot diffs catch unintended style changes.
- **Automated a11y** — axe-style audits run on every component.

Documentation examples double as test fixtures — write them once, use them twice.
