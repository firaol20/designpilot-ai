# Component: Card

## Purpose

A contained surface grouping related content and actions — the fundamental building block of dashboards, feeds, and collections.

## When to Use

- Presenting discrete, self-contained items (products, articles, metrics, records).
- Grouping content that shares a boundary or tap target.
- Repeating items in grids/lists where each needs visual containment.

## When NOT to Use

- For simple list items — a divider-separated list row is lighter.
- As decoration — cards for everything creates "card soup" and visual noise.
- When the whole card isn't the interaction — nested interactive elements inside clickable cards cause confusion.

## Anatomy

- **Container**: surface color, border or subtle shadow, consistent radius.
- **Header** (optional): title, icon, actions menu.
- **Media** (optional): image/thumbnail area.
- **Body**: primary content — title, description, metadata.
- **Footer** (optional): actions, metadata, status.

## Variants

| Variant | Use |
|---|---|
| **Contained** | Default — border + surface, subtle or no shadow |
| **Elevated** | Floating above content (dropdowns, dialogs use elevation) |
| **Outlined** | Emphasized boundary, minimal fill |
| **Interactive** | Whole card clickable/navigable — hover/focus states required |
| **Selectable** | Checkbox/toggle selection state |

## States

- **Default**: resting appearance.
- **Hover** (interactive): subtle lift/shadow/border emphasis.
- **Focus-visible**: ring for keyboard navigation.
- **Selected**: distinct border/background + check indicator.
- **Disabled**: reduced opacity, no interaction.
- **Loading**: skeleton card matching layout.

## Content Selection — Cards Are Decision Surfaces

A card is a **compressed version of its detail page** — it exists to help users decide what to open, not to contain everything.

Process:
1. List ALL information the detail view has (name, price, specs, reviews, delivery time…).
2. Keep only what aids the *selection decision* — usually image, title, 1–3 key attributes, price/status.
3. Cut the rest — long descriptions, secondary specs, step-by-step content belong on the detail page.

If everything on the card matters equally, the hierarchy is broken — the card should have a clear visual priority (image/title dominant, metadata secondary).

## Edge-Case Testing

Design for data you don't control:

- **Long names/titles** — define truncation (`line-clamp`) or wrapping rules; "Some very long na…" is acceptable, layout breakage is not.
- **Missing images** — specify a placeholder (icon, colored block, initials) — never a collapsed hole.
- **Missing optional fields** — decide whether the row collapses, shows "—", or hides.
- **Extreme content** — 1-char names, 500-char descriptions, empty states inside cards.

## Clickability

Cards that navigate must *look* clickable: subtle elevation or border contrast against the page background, plus hover/focus feedback (lift, border emphasis). A card that looks identical to static content won't be clicked — and users won't know it leads anywhere.

## Behavior Rules

- **Whole-card click vs inner actions**: if the card navigates, inner buttons need `stopPropagation`-equivalent behavior and clear visual separation.
- **Consistent internal padding**: all cards in a collection share padding tokens.
- **Height behavior**: grids align cards to equal height; content truncates gracefully (line-clamp) not breaks layout.
- **Grid responsiveness**: `auto-fill`/`auto-fit` grids adapt column count to width.

## Accessibility

- Interactive cards: make the card a link/button or ensure a clear primary action inside; don't make divs clickable.
- Heading hierarchy inside cards: card title as `h3`/`h4` under page `h2`.
- Images inside need alt text.
- Selected state announced (`aria-pressed`, `aria-selected`, or checkbox semantics).
- Focus order: card-level action before inner actions.

## Platform Notes

- **Web**: hover states, cursor pointer on interactive cards.
- **iOS**: grouped list style is the native equivalent; cards less common in pure iOS lists.
- **Android**: Material cards with elevation; clickable cards get ripple.
- **Flutter/RN**: `Card`/`MaterialCard` widgets or custom containers; ink ripple on Android.

## Anti-Patterns

- Cards inside cards inside cards.
- Every element on the page is a card — hierarchy flattens.
- Interactive cards containing multiple competing clickable areas.
- Inconsistent padding/radius across a card collection.
- Shadows on every card — elevation should mean something.

## Checklist

- [ ] Card has clear purpose and containment.
- [ ] Internal padding consistent with system tokens.
- [ ] Interactive cards have all states (hover, focus, selected).
- [ ] Click target vs inner actions don't conflict.
- [ ] Grid aligns heights and truncates content gracefully.
- [ ] Heading hierarchy maintained inside cards.
- [ ] Not overused — lists/dividers where appropriate.
