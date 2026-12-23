# Pattern: Microcopy & UX Writing

## Purpose

The words inside buttons, dialogs, errors, and empty states. Small text, outsized impact — microcopy determines whether users predict outcomes correctly and trust the interface.

## When to Use

Always — every interactive label is microcopy. This file governs the short functional strings, not marketing copy (that's the copywriter's domain).

## Button Labels

- **Verb + object, specific**: "Add to favorites", "Delete 3 files", "Save changes" — never "OK", "Submit", "Click here", or bare "Next" when "Next step"/"Continue" fits.
- **Predict the outcome**: the label should tell the user what happens *after* the click. "Complete purchase" beats "Continue" when money is involved — ambiguity at commitment points breeds abandonment and regret.
- **Short but not cryptic**: "Add this product to favorites" is too long; "Favorite" is too vague. "Add to favorites" is the sweet spot.
- **Destructive labels name the action**: "Delete account", not "Yes".

## Confirmation Dialogs

- **No double negatives.** "Cancel your subscription?" + buttons "Cancel / Yes" is a trap — which cancel wins? Instead: question states the action, buttons restate it: **"Keep subscription" / "Cancel subscription"**.
- **Name the specific thing when possible**: "Delete 'Q3-report.pdf'?" with "Keep file" / "Delete file" removes all doubt.
- **Button order**: safe action first (left/top on mobile), destructive last — or follow platform convention consistently.

## Error Messages

- State what happened **and how to fix it**: "No internet connection. Try restarting your router." — never a dead-end error.
- Plain language over technical jargon; the user didn't cause the error by being stupid.

## Tone

- Contractions ("don't", "it's") make UI feel human — unless the brand is formal/enterprise, where full forms fit better.
- Match the product's personality (see `design-personality.md`) — playful products can be playful in errors; banks cannot.
- **Voice vs. tone**: voice is the product's constant personality (how it always sounds); tone shifts with the situation (an error message is more restrained than a success message). Define voice once; modulate tone per context.
- **Aim for ~6th-grade reading level** — clear, simple, direct. Reduce jargon unless the audience is expert; err on the simpler side for clarity. This isn't dumbing down; it's removing friction.
- **Calibrate technicality to the audience**: a devtools product can say "rate-limited"; a consumer app cannot.

## Never

- **Lorem ipsum in deliverables** — it makes layouts look broken and hides real text-length problems. Use realistic placeholder copy (write plausible content, even if throwaway).
- Placeholder text that disappears and takes the label with it — labels must persist (see `components/input.md`).
- Jargon, Latin, or cute wordplay on critical paths (checkout, delete, payment) — unless the audience is expert.

## Checklist

- [ ] Every button label predicts its outcome.
- [ ] No ambiguous "Yes/No/Cancel/OK" in confirmations.
- [ ] Errors include a recovery path.
- [ ] Reading level is simple (~6th grade); jargon only where the audience expects it.
- [ ] Tone matches product personality.
- [ ] No lorem ipsum or placeholder gibberish in reviewed output.
