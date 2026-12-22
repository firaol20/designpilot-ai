# Audit Report — Deploybase API Keys (without skill)

> Baseline output for `benchmarks/results/devtool-api-keys-2026-12-22-without-skill/`. Direct implementation, no methodology.

## Method

- `scripts/audit_accessibility.py` heuristic scan.
- Browser DOM checks: render, overflow measurement.

## Summary

| Category | Status | Findings |
|---|---|---|
| Visual quality | ⚠️ | Competent generic admin look — light theme, blue primary button, rounded cards. Functional but undifferentiated; emoji in UI (🔑 title, ⚠️ warning, 📋 copy). Human review pending |
| UX & usability | ⚠️ | Core flows present (create, secret-once, revoke confirm) but less precise: revoke dialog doesn't show key prefix, `alert()` used for copy feedback, no toast system |
| Consistency | ⚠️ | Internally consistent styling but ad-hoc — no token system, values scattered |
| Responsiveness | ❌ | **Horizontal overflow measured**: scrollWidth 637px vs clientWidth 317px — table doesn't adapt, content clipped on mobile |
| Accessibility | ⚠️ | 0 errors / **17 warnings**: onclick handlers without keyboard alternatives flagged, unlabeled checkboxes, label associations missing. Several are false positives (native buttons) but the unlabeled inputs are real |
| Implementation quality | ⚠️ | Works on desktop; `alert()` dialogs; clipboard without fallback handling; no Escape-to-close; no focus management in modals |

## Critical / Major Findings

1. **Horizontal overflow on mobile** (637px vs 317px viewport) — table has no responsive strategy.
2. **Emoji in UI** (🔑, ⚠️, 📋) — violates platform conventions for a developer tool; screen readers announce them.
3. **Unlabeled scope checkboxes** — screen reader users get unnamed inputs.
4. **No keyboard/focus management in modals** — focus not trapped or restored; Escape doesn't close.

## Verdict

**Pass with issues — baseline quality.** Desktop-usable but fails mobile responsiveness, has accessibility gaps the heuristic flags, and uses emoji/generic patterns that mark it as unconsidered output. This is the honest "without guidance" result.
