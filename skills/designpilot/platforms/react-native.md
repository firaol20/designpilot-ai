# Platform: React Native

React Native conventions for iOS and Android apps. Load this when the target is a React Native app (bare or Expo).

## 1. Component Model

- Core primitives: `View` (≈ div), `Text` (all text must be inside `Text`), `Image`, `ScrollView`, `FlatList`/`SectionList` for lists.
- `StyleSheet.create` for styles; styles are JS objects, not CSS — no cascading, no selectors.
- Platform-specific files: `Component.ios.tsx` / `Component.android.tsx` for genuine platform divergence.

## 2. Layout

- Flexbox only (default `flexDirection: 'column'` — opposite of web CSS).
- Yoga layout engine handles flexbox; percentages and `flex` behave like web.
- Safe areas: `SafeAreaView` or `react-native-safe-area-context` — never place content under notches/home indicators.
- Keyboard: `KeyboardAvoidingView` behavior differs per platform (iOS `padding`, Android usually `height` or handled by `adjustResize`).

## 3. Navigation

- Pick one library and stay consistent: React Navigation (most common), Expo Router, or native-stack navigators.
- Bottom tabs for 3–5 primary destinations; native stack for detail flows.
- Match platform conventions: iOS expects edge-swipe back; Android expects system back and up affordances.

## 4. Styling and Theming

- Centralize tokens (colors, spacing, typography) — typically a theme object + `useTheme` hook or context.
- Support dark mode via `useColorScheme` and semantic color tokens.
- Platform font differences: iOS San Francisco vs Android Roboto — define per-platform font stacks in tokens.
- Units are density-independent (dp/pt) — no px, no rem; sizes are unitless numbers.

## 5. Touch and Interaction

- `Pressable`/`TouchableOpacity` for interactions; minimum touch target 44pt/48dp.
- `ActivityIndicator` for indeterminate loading; skeleton components for content loading.
- Haptics (`expo-haptics` or native modules) for confirmation feedback where appropriate.
- Hover does not exist — design for touch first.

## 6. Lists and Performance

- `FlatList`/`SectionList` with `keyExtractor`, `getItemLayout` where possible, `React.memo`/`useCallback` for row components.
- Never use `ScrollView` for long dynamic lists.
- Images: explicit dimensions to prevent layout shift; caching libraries for remote images.

## 7. Platform Differences to Respect

| Concern | iOS | Android |
|---|---|---|
| Back navigation | Edge swipe, no hardware back | System back button/gesture |
| Alerts | Action sheets common | Dialogs common |
| Date pickers | Wheels/drums | Calendars/material pickers |
| Shadows | `shadow*` props | `elevation` |
| Font | San Francisco | Roboto |

## 8. React Native Anti-Patterns

- Inline styles in lists causing re-renders; styles not extracted or memoized.
- `ScrollView` wrapping `FlatList` (nested virtualized list warnings).
- Hardcoded platform assumptions (iOS-only gestures on Android).
- Ignoring safe areas and keyboard avoidance.
- Accessing native modules on the wrong platform without guards.
