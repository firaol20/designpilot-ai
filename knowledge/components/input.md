# Component: Input / Form Field

## Purpose

Collects user data. The highest-friction component — every field is a place users abandon.

## When to Use

For any user-provided data: text, numbers, selections, dates.

## When NOT to Use

- For choices among ≤4 options — radio buttons or segmented control are faster.
- For toggles — that's a switch, not an input.

## Anatomy

- **Label**: always visible, above the field. Placeholder is NOT a label.
- **Input**: correct type (`email`, `tel`, `number`, `date`) and `inputmode` for mobile keyboards.
- **Helper text**: optional, below field — format hints, requirements.
- **Error message**: below field, replaces helper text when invalid.
- **Required indicator**: asterisk or "(required)" — be consistent.

## States

- **Default**: neutral border, clear label.
- **Focus**: visible focus ring + optional border emphasis.
- **Filled**: same as default (value is the signal).
- **Disabled**: reduced opacity, not focusable, `disabled` attribute.
- **Read-only**: looks like text but selectable; distinct from disabled.
- **Error**: error border + icon + message in semantic error color.
- **Success** (optional): check for validated fields — use sparingly.

## Behavior

- **Validation timing**: on blur or submit — never per-keystroke except inherently constrained formats.
- **Error messages**: say what's wrong AND how to fix: "Password needs at least 8 characters" not "Invalid".
- **Preserve input**: never clear user-entered data on error.
- **Autofill/password managers**: proper `autocomplete` attributes, `name` attributes, don't fight the browser.
- **Input masks**: format-as-you-type for phone/card/date where it helps; don't mask free text.

## Types and Mobile Keyboards

| Data | Input type | Mobile keyboard |
|---|---|---|
| Email | `type="email"` | email keyboard with @ |
| Phone | `type="tel"` | numeric pad |
| Number | `type="number"` or `inputmode="decimal"` | numeric pad |
| URL | `type="url"` | URL keyboard |
| Search | `type="search"` | search keyboard |

## Compound Fields

- **Select**: for >4 fixed options; searchable select (combobox) for long lists.
- **Textarea**: auto-grow or fixed rows; character count for limited fields.
- **Checkbox group**: multiple selections from a visible list.
- **Radio group**: single selection from ≤5 visible options.
- **Date picker**: native input where acceptable; custom picker needs full keyboard support.

## Accessibility

- Programmatic label association: `for`/`id` or `aria-labelledby`.
- Error messages linked via `aria-describedby`.
- Required fields: `required` attribute + `aria-required`.
- Don't use placeholder as the only label — it disappears on input.
- Group related fields with `fieldset`/`legend`.

## Checklist

- [ ] Visible label for every field.
- [ ] Correct input type and inputmode.
- [ ] Validation on blur/submit with helpful messages.
- [ ] Input preserved on error.
- [ ] All states styled including error and disabled.
- [ ] Autofill works (autocomplete attributes).
- [ ] Mobile keyboard appropriate.
