# Layout: Form Page

## What It Is

A page dedicated to collecting structured input — settings forms, applications, data entry, profile editing.

## When to Use

- Forms too long for a modal or inline context.
- Standalone creation flows (new project, signup, application).
- Editing an entity's full record.

## When NOT to Use

- 1–3 field inputs — inline or modal suffices.
- Sequential dependent steps — use wizard (`patterns/multi-step-forms.md`).
- Search/filter inputs — those live in toolbars.

## Anatomy

```
┌────────────────────────────────────────┐
│ ← Back          Form title             │
│                Description/context     │
├────────────────────────────────────────┤
│                                        │
│  Section heading                       │
│  ┌──────────────────────────────────┐  │
│  │ Label                            │  │
│  │ [input                        ]  │  │
│  │ Helper text                      │  │
│  └──────────────────────────────────┘  │
│                                        │
│  Section heading                       │
│  ...                                   │
│                                        │
├────────────────────────────────────────┤
│              [Cancel]  [Save changes]  │
└────────────────────────────────────────┘
```

### Header

- **Back/cancel**: exits without saving; warns if dirty.
- **Title**: action + object ("Edit profile", "New invoice") — verb-first.
- **Context**: what this form is for, one line max.

### Sections

- **Group related fields** under headings — "Personal info", "Billing address".
- **Single column on mobile; consider two-column on desktop** for short related fields (first/last name).
- **Required marking**: consistent indicator; better yet, mark optional fields when most are required.

### Footer Actions

- **Primary**: the save/submit action — right-aligned on desktop, full-width bottom on mobile.
- **Secondary**: Cancel/Back — never equally prominent as primary.
- **Destructive** (if editing): "Delete" separated far from save actions, visually distinct.

## Single vs Multi-Column

- **Single column**: fastest completion, best for mobile, works for any field count — default choice.
- **Two-column**: only for short related pairs (city/state, first/last name); never for unrelated fields side-by-side.
- Eye-tracking research consistently shows single-column forms complete faster.

## States

- **Pristine**: empty or pre-filled form.
- **Dirty**: unsaved changes — warn on navigation away.
- **Validating**: per-field on blur; form-level on submit.
- **Submitting**: button shows progress, form disabled, double-submit prevented.
- **Success**: redirect or confirmation + clear next step.
- **Error**: summary at top for multi-error; field errors inline; preserve ALL input.

## Behavior Rules

- **Smart defaults**: pre-fill what you know; don't ask for derivable data.
- **Progressive disclosure**: hide advanced/rare fields behind "More options".
- **Inline validation**: format checks on blur; don't block typing.
- **Keyboard**: Tab order follows visual order; Enter submits in single-form contexts.
- **Autosave** (for long forms): indicate save state subtly; don't trap users with save buttons.

## Responsive

- **Desktop**: constrained measure (~640–720px) — forms shouldn't span full width.
- **Mobile**: single column always; full-width inputs; sticky footer actions optional for long forms.
- Labels above inputs (never beside) on small screens.

## Accessibility

- Every field labeled programmatically.
- Error summary linked to fields.
- Required fields announced.
- Focus moves to first error on failed submit.
- Help text associated via `aria-describedby`.

## Checklist

- [ ] Title is action + object.
- [ ] Sections group related fields logically.
- [ ] Single-column default; two-column only for related pairs.
- [ ] Primary action obvious; destructive separated.
- [ ] Dirty-state navigation warning.
- [ ] All input preserved on error.
- [ ] Submitting state prevents double-submit.
- [ ] Constrained width on desktop.
- [ ] Keyboard flow logical.
