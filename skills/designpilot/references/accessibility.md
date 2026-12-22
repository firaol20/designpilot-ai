# Accessibility

Designing interfaces usable by everyone, including people using assistive technology. Load this file for any interface work — accessibility is a requirement, not an enhancement.

## 1. Standards and Levels

- **WCAG 2.2** is the reference standard. Levels: A (minimum), AA (target for most products), AAA (specialized).
- Aim for **WCAG AA** as the baseline; treat AAA criteria where practical.
- Accessibility overlaps heavily with good UX: clear language, predictable behavior, and feedback help everyone.

## 2. Perceivable

### Contrast

- Normal text: **4.5:1** minimum against its background.
- Large text (≥18pt or ≥14pt bold): **3:1** minimum.
- UI components and meaningful graphics: **3:1** against adjacent colors.
- Never convey meaning by color alone — pair with icon, text, shape, or pattern.

### Text and media

- Don't disable zoom; layouts must survive 200% zoom.
- Images need meaningful alt text; decorative images get empty alt (`alt=""`).
- Icons that act as controls need accessible names.
- Captions/transcripts for audio and video where applicable.
- Avoid content embedded in images — text must be real text.

## 3. Operable

### Keyboard

- Everything interactive must be reachable and operable by keyboard alone.
- Logical tab order matching visual order.
- **Visible focus indicators** on every focusable element — never remove outlines without an equivalent replacement.
- No keyboard traps; Escape should close overlays.
- Skip links for long navigation.

### Input and timing

- Enough time to complete tasks; no unexpected time limits.
- Motion triggered by interaction needs a pause/stop mechanism (see `interaction-motion.md`).
- Touch targets ≥44×44pt / 48×48dp with spacing.

## 4. Understandable

- Page language declared (`lang` attribute).
- Consistent navigation and identification of components.
- Labels for every input; instructions before the point of need.
- Error messages identify the field and describe the fix.
- No surprising context changes on focus or input.

## 5. Robust

- Valid, semantic HTML — prefer native elements (`button`, `nav`, `main`, `label`) over ARIA-rebuilt divs.
- ARIA only when native semantics are insufficient; wrong ARIA is worse than none.
- Status messages (loading, success, errors) announced via live regions where needed.
- Custom components must expose role, name, state, and value correctly.

## 6. Common Failures to Check

- `div`/`span` with click handlers but no role, keyboard support, or focusability.
- Placeholder text used as the only label.
- Icon-only buttons without accessible names.
- Focus styles removed (`outline: none`) with no replacement.
- Modals that don't trap focus or return focus on close.
- Low-contrast text (especially muted grays, placeholder text, disabled states).
- Content that only appears on hover.
- Positive `tabindex` values breaking natural order.

## 7. Accessibility Checklist

- [ ] Contrast verified for all text and meaningful UI.
- [ ] Full keyboard path through the interface with visible focus.
- [ ] Semantic landmarks and headings structure the page.
- [ ] Every input has a programmatic label.
- [ ] Dynamic updates announced appropriately.
- [ ] Touch targets sized and spaced correctly.
- [ ] Zoom to 200% and reflow at 320px without loss of content.
- [ ] Reduced-motion preference respected.
- [ ] Form errors identified and described in text.
