# Pattern: Depth, Shadows & Gradients

## Purpose

Elevation and surface treatment — how the interface communicates what's above what, and where visual richness belongs.

## Shadows

**Drop shadows** lift elements off the surface — they signal interactivity and layering.

Rules:
- **Soft shadows win**: high blur radius + low opacity (~5–15%) + slightly increased vertical offset. Hard, dark, close shadows look dated and heavy.
- **Never pure `#000000` shadow color** — use a dark tint from your neutral ramp (e.g., the shade of your ink color). Colored shadows matching the element's hue look more natural.
- **Only on interactive/lifted elements** — buttons, cards, popovers, FABs. Text, labels, and static content should NOT have shadows; shadow on text reads as a rendering bug.
- **Dark mode inverts the logic**: don't switch to white shadows — instead lighten the *surface* behind the element (elevation via lighter background steps, shadows barely visible or removed).
- **Subtle button-text shadow** is acceptable as a last resort for white text on bright fills — but fixing the color contrast is always better.

**Inner shadows** (inset) make elements look pressed-in/sunken. Rarely appropriate — they read as holes or inputs; use only for deliberately "recessed" well/tile treatments, never on clickable elements.

## Gradients

Gradients add depth, dimension, and memorability — and are among the most overused AI-design tells when applied carelessly.

Rules:
- **Smooth transitions only** — blend between hues that are close on the wheel (same hue, lightness/saturation shift; or hue shifted ~20–25°). Harsh complementary jumps create muddy gray bands in the middle — the #1 gradient tell.
- **Prefer subtle over showy** — a gentle light-to-dark shift on a hero or button reads premium; a full-spectrum rainbow reads generated.
- **Linear and radial are the workhorses**; conic/angular is rare and distracting; mesh gradients are decorative art — avoid in product UI.
- **Gradients on overlays**: photo text overlays work best as gradients (dark where text sits → transparent), keeping the photo visible.
- **Ration them**: if every card, button, and background has a gradient, none stands out. One gradient moment per view max — hero, CTA, or brand surface.
- **Never gradient body text or small UI text** — gradients belong to surfaces and imagery, not reading content.

## Elevation Systems (Preferred Alternative)

Many modern systems (Material You, Fluent, Apple HIG) express depth through **surface lightness steps** rather than shadows — especially in dark mode. Define elevation as a scale of background colors (canvas → surface → raised → overlay) and use shadows only where physical lift is needed. Consistent elevation beats inconsistent shadow values.

## Checklist

- [ ] Shadows soft, tinted (not black), only on interactive/elevated elements.
- [ ] No shadows on text or static content.
- [ ] Dark mode uses surface steps, not white glows.
- [ ] Gradients smooth (same-hue family), subtle, and rationed.
- [ ] No gradient text; overlays use gradient fades correctly.
- [ ] Elevation strategy is consistent across the product.
