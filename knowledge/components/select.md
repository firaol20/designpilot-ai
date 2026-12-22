# Component: Select / Combobox

## Purpose

Lets users choose one option from a list. The right variant depends on option count and whether users know what they're looking for.

## Choosing the Right Variant

| Options | User knows choice? | Use |
|---|---|---|
| ≤4, always visible | Yes | **Radio group** or **segmented control** |
| ≤10 | Mostly | **Select dropdown** |
| >10 or searchable | Maybe not | **Combobox** (searchable select) |
| Many + multi-select | Varies | **Multi-select combobox** with chips |

Rule: if users must remember options to choose correctly, show them — don't hide behind a dropdown.

## Anatomy — Select

- **Trigger**: shows current selection or placeholder ("Select country…"); chevron indicates dropdown.
- **Options list**: scrollable, keyboard-navigable, selected state visible.
- **Groups** (optional): optgroup-style headers for categorization.
- **Clear option** (optional): "None" or clear button for optional fields.

## Anatomy — Combobox

- **Input**: editable text field with dropdown of matches.
- **Filtering**: options filter as user types (client-side) or query (server-side with debounce + loading state).
- **Selection**: click or Enter selects; input shows chosen value.
- **"Add new" option** (optional): when creating entries on the fly.

## States

- **Default / placeholder**: prompt text, not a fake selection.
- **Open**: list expanded, first/selected option highlighted.
- **Selected**: checkmark or filled state on chosen option.
- **Disabled**: whole control inactive, `disabled`.
- **Loading** (combobox): spinner in input while fetching.
- **Empty results** (combobox): "No matches" + suggestion or create-new.
- **Error**: field-level validation like any input.

## Behavior Rules

- **Keyboard**: arrows navigate, Enter selects, Esc closes, typing jumps to matches (native select) or filters (combobox).
- **Click-outside closes**; focus returns appropriately.
- **Long lists**: virtualize or cap height with scroll; keep selected option visible on open.
- **Mobile**: native picker wheels are often better than custom dropdowns — use platform pickers where available.

## Accessibility

- `role="combobox"`/`listbox`/`option` pattern for custom implementations; native `<select>` is simplest and most robust.
- `aria-expanded`, `aria-activedescendant`, `aria-selected` managed correctly.
- Label association same as inputs.
- Never use a custom dropdown without full keyboard support.

## Anti-Patterns

- Custom dropdowns rebuilt when native `<select>` suffices.
- Selects for binary choices (use toggle/checkbox).
- Dropdowns hiding 4 options that could be radio buttons.
- Combobox without a clear "no results" state.
- Multi-select without showing selected chips — users lose track of choices.

## Checklist

- [ ] Variant matches option count and user knowledge.
- [ ] Selected value always visible on trigger.
- [ ] Full keyboard navigation.
- [ ] Long lists scroll/virtualize properly.
- [ ] Mobile uses appropriate native picker.
- [ ] Error/disabled states styled.
- [ ] Custom implementation has correct ARIA.
