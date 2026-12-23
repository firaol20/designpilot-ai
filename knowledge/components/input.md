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

## Compound Fields — Choosing the Right Control

Pick the control by option count and selection mode, not habit:

| Situation | Control |
|---|---|
| 2–4 mutually exclusive options | **Radio buttons** (all visible, one tap) |
| >4–5 options, fixed list | **Select/dropdown** — add search inside for very long lists (countries, users) |
| Multiple selections from visible list | **Checkboxes** |
| Instant on/off that applies immediately (settings) | **Switch** — no submit needed |
| Numeric range where precision isn't critical | **Slider** — pair with text fields for exact entry |
| Free-form text | **Text input** |

Rules of thumb:
- Dropdowns for short lists hide options behind a click — radio buttons are faster for ≤4 choices.
- Always give dropdowns a visible scrollbar/affordance so users know it scrolls.
- Switches are for settings that take effect immediately; checkboxes belong in forms that submit.
- Constrain field width to the data: card number, ZIP, expiry get short fields; don't make every input full-width.

## Form-Level Rules

- **Shorter is better** — every unnecessary field costs completions. If a field isn't required for the task, cut it.
- **Remind users why the form matters** — a headline above the form ("Get weekly recipes") restores motivation at the point of friction.
- **Design every state for every control** — default, hover, focus, filled, error, disabled, success. Unstyled states are unfinished UI.
- **Placeholder becomes label pattern** (floating labels) works, but requires enough height and must keep a persistent label visible after input — see Anatomy.
- **Never lose entered data** — errors and validation must preserve all user input.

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
