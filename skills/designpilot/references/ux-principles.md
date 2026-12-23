# UX Principles

How to design for real users: flows, information architecture, navigation, forms, and feedback. Load this file when designing interactions, flows, or evaluating usability.

Deeper material lives in `knowledge/ux/`: usability criteria, the 7-factor UX quality model, research methods, interaction-design dimensions, mobile web guidelines, and data visualization.

## 0. UX Quality Factors

A design is good UX only when it satisfies the whole system, not just usability:

- **7 factors** (Morville's honeycomb): useful, usable, findable, credible, desirable, accessible, valuable. A polished but unfindable or incredible product still fails.
- **5 usability characteristics**: effectiveness (goals achieved accurately), efficiency (fast), engagement (pleasant), error tolerance (recovery designed in), ease of learning (matches mental models).
- **Utility + usability = usefulness** — the most usable feature nobody needs is still useless.
- Test: does it give value? Is it simple to use? Do users enjoy it?

## 1. User Flows

- Map the path from user entry to goal completion before designing screens.
- Every step should earn its place — remove steps, combine screens, or defer decisions.
- Design the unhappy paths too: wrong input, empty results, errors, back navigation.
- The primary flow should be the shortest reasonable path; progressive disclosure handles the rest.
- Never trap the user: every screen needs an obvious way forward or back.

## 2. Information Architecture

- Organize content by user mental models, not by database structure.
- Label things with the user's words, not internal jargon.
- Keep navigation shallow — deep hierarchies hide content.
- Search and filtering matter more as content grows; provide them before users ask.
- Prioritize: what users need most should be most reachable.

## 3. Navigation

- Navigation patterns by context:
  - **Top nav / header**: few top-level sections, desktop-friendly.
  - **Side nav / sidebar**: many sections, app dashboards, desktop.
  - **Bottom nav / tab bar**: 3–5 primary destinations, mobile apps.
  - **Hamburger menus**: acceptable on mobile web but hide destinations — use when necessary.
- Current location must always be visible.
- Breadcrumbs help in deep hierarchies; back buttons matter on mobile.
- Navigation labels should be stable — don't rename sections between screens.

## 4. Forms and Validation

- Label every field visibly; placeholder text is not a label.
- Validate on blur or submit, not on every keystroke — unless the input is inherently constrained (e.g., card number formatting).
- Show errors next to the field, in plain language, with a suggested fix.
- Match input types to data (`type="email"`, `inputmode="numeric"`) for correct mobile keyboards.
- Minimize required fields; explain why unusual data is needed.
- Support autofill and password managers; don't fight them.
- Long forms: group related fields, show progress, allow saving drafts.
- Destructive actions need confirmation or undo — never silent destruction.

## 5. Feedback and States

Every async or stateful element needs deliberate feedback:

- **Loading**: show progress within ~100ms perception threshold; skeleton screens beat spinners for content.
- **Success**: confirm the outcome, then get out of the way.
- **Error**: say what happened and what the user can do; never show raw error codes.
- **Empty states**: explain why it's empty and offer the action that fills it ("No projects yet — create your first"). Never show a blank void.
- **Partial/edge states**: zero results in a list, single-item lists, very long content — design for them.

## 6. Interaction Design

- Direct manipulation beats abstract controls where possible.
- Destructive actions are visually distinct and confirmed.
- Undo beats confirm dialogs for reversible actions.
- Defaults should serve the majority case.
- Don't make users remember information across screens — carry context forward.
- Match users' mental models — follow existing real-world conventions (swipe, checkbox, dropdown) before inventing interactions.
- Response time expectations: instant (<100ms), noticeable delay needs feedback (~1s), >10s needs progress indication.

## 7. Mobile Usability

See `knowledge/ux/mobile-web.md` for full mobile-context guidelines (microtasking/local/boredom modes, unstable connections, cross-device continuity). Core rules:

- Thumb zones: primary actions within comfortable reach; destructive actions away from primary tap zones.
- Touch targets: minimum ~44×44pt (iOS) / 48×48dp (Android) — see `accessibility.md`.
- Gestures supplement, never replace, visible controls — hidden gestures are undiscoverable.
- One-handed use: top-of-screen navigation and bottom-anchored actions work best.
- Mobile input: correct keyboard types, input masks, autofill.
- Assume variable connectivity: design for slow networks and offline states.

## 8. Content and Microcopy

- Buttons say what they do: "Save changes" not "Submit".
- Error messages are helpful, not blameful: "Password needs at least 8 characters" not "Invalid input".
- Empty states teach the interface.
- Loading text should set expectations: "Saving…" beats a bare spinner.

## 9. UX Review Checklist

- [ ] Primary goal achievable in minimal steps.
- [ ] All states designed: loading, empty, error, success.
- [ ] Forms validate helpfully and accessibly.
- [ ] Navigation shows current location and offers a way back.
- [ ] Destructive actions are safe.
- [ ] Mobile: touch targets, thumb reach, correct keyboards.
- [ ] Feedback exists for every action.
