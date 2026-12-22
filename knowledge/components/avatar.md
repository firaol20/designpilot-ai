# Component — Avatar

> User/entity representation: profile pictures, initials, group stacks.

## Purpose

Avatars identify people compactly. They appear in headers, comments, member lists, activity feeds, and assignee pickers. The core problem: images may be missing, broken, or inappropriate — avatars must degrade gracefully to initials.

## Anatomy

- **Shape**: circle (people) — consistent across the product.
- **Sizes**: xs (20px), sm (28–32px), md (40px), lg (56–64px), xl (80px+). Pick per context; don't scale arbitrarily.
- **Content priority**: photo → initials → icon/placeholder. Never broken-image icon.
- **Initials**: first letter of first + last name ("AK" for Alex Kim). Single names → first 2 letters max.

## States

| State | Treatment |
|---|---|
| Photo loaded | Image, `object-fit: cover` |
| No photo / error | Initials on deterministic color (hash name → palette color) |
| Loading | Skeleton or neutral placeholder |
| Presence | Optional status dot (online/away/busy) — bottom-right, 25–30% of diameter, ring in surface color |
| Group/stack | Overlapping circles, -25% overlap, max ~5 visible then "+N" counter |

## Rules

- **Deterministic colors**: same name → same color everywhere (hash to a small palette, e.g., 8 hues at fixed lightness for contrast).
- **Initials contrast**: text on avatar background must meet 4.5:1 — test each palette color.
- **Alt text**: photo avatars get `alt="Alex Kim's avatar"` or empty `alt` when adjacent to the name (redundant); initials avatars can be `aria-hidden` if name is adjacent.
- **Presence dots**: color + label needed (green dot alone is ambiguous — pair with sr-only "online" or visible label in dense contexts).
- **Never** use emoji, silhouettes, or generic "user" icons as primary avatars when a name exists.

## Platform Notes

- **iOS**: circular avatars standard; initials fallback common in Contacts/Messages.
- **Android**: Material uses circular avatars with initial fallback — match.
- **Web**: `border-radius: 50%`; ensure images are square (request/crop square).

## Checklist

- [ ] Graceful fallback: photo → initials → neutral placeholder, never broken image
- [ ] Deterministic color for initials (consistent per person)
- [ ] Initials contrast ≥4.5:1 on their background
- [ ] Sizes from a defined scale
- [ ] Presence indicator has non-color label
- [ ] Group stacks cap at ~5 with "+N"
- [ ] Alt text doesn't duplicate adjacent name
