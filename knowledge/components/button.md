# Component: Button

## Purpose

Triggers an action. The most-used interactive element — its clarity determines whether users can act.

## When to Use

For any discrete action: submit, save, delete, navigate, toggle.

## When NOT to Use

- For navigation that should look like navigation — styled links or nav items.
- For many choices — use radio group, select, or segmented control.
- For actions that need rich content (icons + descriptions) — cards or list items.

## Anatomy

- **Label**: verb + noun, specific: "Save changes" not "Submit" or "OK".
- **Variant**: visual weight communicates importance (see below).
- **Icon** (optional): reinforces meaning; must not replace the label for critical actions.
- **Size**: consistent scale (sm/md/lg); touch target ≥44px on mobile regardless of visual size.

## Variants

| Variant | Use for | Rule |
|---|---|---|
| **CTA** | The conversion action — calls the user to *do* something (sign up, buy, subscribe) | Largest, most prominent; usually filled primary |
| **Primary** | The main action that helps the user proceed (Continue, Save, Next step) | Max ONE per view/section |
| **Secondary** | Supporting/alternative actions (Back, Cancel, Edit) | Quieter style — outline/ghost |
| **Tertiary/Ghost** | Low-emphasis, situational actions (share, bookmark) | Smallest, subtlest |
| **Destructive** | Irreversible/dangerous actions | Distinct color + confirmation |
| **Link-style** | Inline actions within text | Looks like a link |
| **VIB** (Very Important Button) | The single highest-stakes action in a flow — checkout, payment, publish | Its label MUST name the consequence: "Complete purchase", not "Continue" |

**CTA vs Primary**: a CTA asks the user to take a *new* action (commit, convert); a Primary button advances them through a process they already started. In a checkout flow, "Complete purchase" is the VIB — every other step's button is just Primary.

## Sizing & Layout

- **Height**: 40–60pt range for touch-friendly buttons; never below 40pt on mobile.
- **Width**: hug the label + ~32pt horizontal padding on web; full-width (minus margins) on mobile forms and CTAs.
- **Button pairs** (Back/Next, Cancel/Confirm): the more important action goes on the **right** (thumb-reach for the ~90% right-handed majority); less important on the left.
- **Icon pairing**: icon + label scans faster; icon-only is acceptable only for universally understood actions (search, close, settings) — and still needs `aria-label` + tooltip.
- **Alignment beats padding**: when a button sits in a form, align it to the form's grid even if that means wider padding — a misaligned button looks broken.

## States

Every button needs all of these:

- **Default** — resting appearance.
- **Hover** (pointer devices) — subtle shift, not a color swap to something unrelated.
- **Focus-visible** — clear ring/outline; never remove without replacement.
- **Active/pressed** — brief press feedback (~100ms).
- **Disabled** — visibly inactive AND `disabled` attribute (not just styling); explain why if not obvious.
- **Loading** — spinner + retained label width (prevents layout shift); button stays disabled during async action.

## Behavior Rules

- One primary action per view — if everything is primary, nothing is.
- Destructive actions: distinct styling + confirmation (dialog) or undo (preferred for reversible).
- Buttons that submit forms live near the submit context, not floating far away.
- Icon-only buttons REQUIRE an accessible name (`aria-label`) and tooltip.

## Accessibility

- Native `<button>` element — never `<div onClick>`.
- `type="button"` default outside forms; `type="submit"` only for form submission.
- Focus order follows visual order.
- Loading state announced via `aria-busy` or status text.

## Platform Notes

- **Web**: cursor pointer, hover states, keyboard Enter/Space activation free with `<button>`.
- **iOS**: tint color for interactive elements; minimum 44×44pt.
- **Android**: Material button styles (filled/tonal/outlined/text); 48×48dp minimum, ink ripple feedback.
- **Flutter/RN**: `ElevatedButton`/`FilledButton`/`TextButton` or `Button` variants; honor platform min touch sizes.

## Checklist

- [ ] Label is a specific verb phrase.
- [ ] Variant matches the action's importance.
- [ ] All states implemented including loading.
- [ ] One primary per context.
- [ ] Destructive actions confirmed or undoable.
- [ ] Touch target ≥44px.
- [ ] Keyboard operable with visible focus.
