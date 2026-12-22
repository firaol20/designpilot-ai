# Platform: Flutter

Flutter cross-platform conventions (Material and Cupertino flavors). Load this when the target is a Flutter app.

## 1. Rendering Model

- Everything is a widget; layout is constraint-based (parent passes constraints, child sizes within them).
- Compose with small single-purpose widgets; avoid deeply nested trees for layout that `Row`/`Column`/`Stack`/`Flex` can express directly.
- `const` constructors wherever possible for rebuild performance.

## 2. Layout

- `SafeArea` for notches/home indicators; `MediaQuery` for size/orientation/breakpoints.
- Responsive: use `LayoutBuilder`, `MediaQuery.sizeOf`, or `Breakpoints`-style helpers; design compact → expanded layouts.
- Avoid fixed pixel sizes for anything that should scale — use flexible/fitted widgets or design-token-driven dimensions.

## 3. Navigation

- Choose one navigation system per app: `Navigator 1.0` (simple), `go_router` (declarative, deep links — preferred for production), or nested navigators.
- Match platform conventions: bottom nav for mobile, navigation rail for wide layouts.
- Provide back behavior that matches platform expectations (Android system back, iOS edge swipe).

## 4. Theming

- Use `ThemeData`/`ColorScheme`/`TextTheme` — never hardcode `Colors.blue` or `fontSize: 16` in widgets.
- Support both `ThemeMode.light` and `ThemeMode.dark`.
- Derive custom colors through `ColorScheme.fromSeed` or explicit schemes.
- Define spacing/radius/elevation tokens in one place (e.g., a `AppTokens`/`AppTheme` class) and consume them everywhere.

## 5. Platform Adaptation

- Flutter runs on iOS, Android, web, desktop. Decide per-target:
  - Use `Platform.isIOS`/`kIsWeb`/`defaultTargetPlatform` checks sparingly — prefer adaptive widgets (`AlertDialog` vs `CupertinoAlertDialog` via platform-aware helpers or `flutter_platform_widgets`-style approaches only if already in the project).
  - Match conventions from `platforms/ios.md` and `platforms/android.md` for the target.
- Touch targets: respect both 44pt and 48dp minimums — use 48dp as the safe default.

## 6. States and Feedback

- `FutureBuilder`/`StreamBuilder` or state management for async states: loading, error, empty, data — all four are mandatory.
- `SnackBar` for transient feedback; dialogs for decisions.
- Skeleton loaders over bare spinners for content.

## 7. Performance

- `ListView.builder`/`GridView.builder` for long lists — never build all children eagerly.
- Profile with DevTools; avoid rebuilding whole trees on small state changes.
- Images: cache (`cached_network_image` if already a dependency), specify dimensions to prevent layout shift.

## 8. Flutter Anti-Patterns

- Hardcoded colors/sizes bypassing ThemeData.
- `setState` at the top of a large tree causing full rebuilds.
- `Column` with unbounded children inside scroll views (overflow errors).
- Ignoring safe areas and keyboard insets (`resizeToAvoidBottomInset`, `Scaffold` handling).
- Platform-specific UX violations (iOS app with FAB-only navigation, etc.).
