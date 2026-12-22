# Platform: iOS

Apple Human Interface Guidelines conventions for iOS apps (SwiftUI/UIKit). Load this when targeting iOS.

## 1. Navigation

- **Tab bar** for 3–5 top-level sections; more than that needs a different structure.
- **Navigation stack** with back button (top-left) and large titles that collapse on scroll.
- **Modals** for focused, self-contained tasks — sheets for short tasks, full-screen for complex ones.
- **Swipe from left edge** = back. Never break this convention.

## 2. Layout and Density

- Layout margins: content respects standard margins (~16–20pt); full-width elements (lists, media) may bleed to edges.
- iOS apps breathe — prefer whitespace and clear grouping over dense data grids.
- Safe areas: never place interactive content under the notch, home indicator, or status bar.
- Minimum tap target: **44×44pt**.

## 3. Typography

- Use the San Francisco system font (SF Pro) — it is the platform convention.
- Use semantic text styles (`.largeTitle`, `.title`, `.body`, `.caption`) so type scales with Dynamic Type.
- **Dynamic Type is required**: layouts must survive the largest accessibility text sizes — plan for truncation, wrapping, and vertical scroll.

## 4. Color and Appearance

- Use semantic/system colors (`Color.primary`, `Color.secondary`) so interfaces adapt to light/dark automatically.
- iOS defines vibrancy and materials for overlays — prefer system materials over custom blur.
- Accent color is used sparingly for interactive/tinted elements.

## 5. Controls and Patterns

- iOS controls have established forms: `List`/`Form` for settings and data, `Toggle`, `Picker`, `Slider`, `Stepper`, segmented controls for 2–5 options.
- Pull-to-refresh is standard on scrollable content.
- Context menus (long-press) and swipe actions on list rows.
- Alerts for critical confirmations only; prefer action sheets for choices.

## 6. Motion

- iOS motion is subtle and physics-based: sheets slide, pushes parallax, springs settle.
- Respect Reduce Motion: replace parallax/zoom transitions with fades.

## 7. iOS Anti-Patterns

- Android conventions leaking in (FABs, material ripples, top tabs).
- Custom back buttons or broken edge-swipe.
- Fixed layouts that break under Dynamic Type.
- Touch targets under 44pt or controls under the home indicator.
- Overusing alerts and action sheets for routine feedback.
