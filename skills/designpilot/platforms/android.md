# Platform: Android

Material Design 3 (Material You) conventions for Android apps. Load this when targeting Android.

## 1. Navigation

- **Navigation bar** (bottom) or **navigation rail** (tablet/large screens) for top-level destinations — 3–5 items with labels and icons.
- **Top app bar** with title; collapsing app bars for content-heavy screens.
- **Back** via system back gesture/button and in-app up navigation — both must work.
- Navigation drawer for secondary destinations when bottom nav isn't enough.

## 2. Layout and Density

- Material layout: 8dp spacing grid, 4dp half-steps.
- Edge-to-edge is the modern default; handle system bars and display cutouts with window insets.
- Minimum touch target: **48×48dp**.
- Responsive: compact (phone), medium (foldable/tablet portrait), expanded (tablet landscape) window size classes drive layout changes.

## 3. Typography

- **Roboto** is the default; **Google Sans** for branding. Use the type scale (display, headline, title, body, label) with defined weights.
- Support font scaling (user font size settings) — layouts must survive 200% text.

## 4. Color and Theming

- **Material You dynamic color**: derive the palette from the user's wallpaper where supported; always provide a static fallback.
- Semantic color roles (`primary`, `onPrimary`, `surface`, `surfaceVariant`, `error`) — never hardcode hex in components.
- Dark theme is standard on Android — design both schemes equally.

## 5. Controls and Patterns

- Material components: `Button` (filled/tonal/outlined/text), `FloatingActionButton` (one per screen, for the primary action), `Card`, `Chip`, `BottomSheet`, `Snackbar`.
- **Snackbar** for transient feedback (with optional action); **dialogs** for decisions requiring acknowledgment; **bottom sheets** for contextual actions and forms.
- Pull-to-refresh via `SwipeRefreshLayout`.
- Lists use `RecyclerView` patterns; prefer Material list components.

## 6. Motion

- Material motion: container transform, shared axis, fade through — meaningful, physics-consistent.
- Respect the system "Remove animations" setting and animator duration scale.

## 7. Android Anti-Patterns

- iOS conventions leaking in (edge-swipe back reliance without system back, iOS-style tab bars).
- Multiple FABs per screen.
- Ignoring window insets (content under system bars/cutouts).
- Fixed layouts that break on foldables or large screens.
- Touch targets under 48dp.
- Hardcoded colors bypassing the Material theme.
