# Mobile Web UX Guidelines

Mobile is not "desktop shrunk" — users are in motion, distracted, on unstable connections, and holding the device one-handed. These guidelines complement `skills/designpilot/platforms/web.md` (responsive breakpoints) with mobile-specific UX constraints.

## Know the usage context

Mobile sessions fall into three modes — design for the mode your product serves:

- **Microtasking** — brief, frenzied bursts: check a balance, reply to a message, track an order. Optimize for speed to completion.
- **Local** — "what's around me": maps, nearby results, transit. Location-aware, glanceable content.
- **Boredom/entertainment** — browsing, media, discovery. Room for richer content and longer sessions.

Context and occasion come first: a banking app used on a train commute must survive distraction, glare, and one-handed use.

## Mobile-first approach

- Design for the smallest platform first, then add complexity upward — don't design desktop and squeeze.
- Group device sizes into a small number of manageable buckets; define content and adaptation rules per group.
- Prefer responsive design (client adapts) unless there's a strong reason for adaptive (server-switched) delivery.
- Follow web standards for flexible layouts; support as many mobile browsers as feasible.

## Navigation on touch

- Prioritize by usage frequency — popular destinations at the top.
- Minimize navigation depth; keep labels clear and concise.
- Provide short-key access to frequent features.
- Touch targets: minimum ~30×30px (older guideline) — modern guidance is 44×44pt/48×48dp; use the larger.
- Links must be visually distinct and show activated state.
- Offer easy switching between mobile and full-site versions if both exist.

## Content discipline

- Respect the small screen: minimum necessary content; don't make mobile users feel short-changed relative to desktop.
- Keep page descriptions short — they become bookmarks.
- Only use universally supported media; avoid plugin-dependent content.

## Minimize user input

Every keystroke on mobile is expensive:

- Short URLs, minimal form fields (collect more later on desktop if needed).
- Alternative input mechanisms where sensible: voice, camera, autocomplete.
- Allow persistent sign-in — the device itself is usually already secured, and re-login friction costs more than the marginal risk.
- Minimize scrolling; prefer single-direction scroll.

## Unstable connections

Mobile networks are patchy — design for failure:

- Retain user data across connection breaks (don't lose a half-filled form).
- Minimize page weight: small images, few requests, no heavy ad networks.
- Assume slow loads; skeleton states over blank screens.

## Cross-device continuity

Users move between mobile and desktop — maintain:

- **Continuity**: log in on mobile → track orders and purchase on desktop seamlessly.
- **Consistency**: offer switching between mobile/desktop versions at will.
- **Brand**: logo and look-and-feel stay consistent across versions — deviation destroys trust.

## When NOT to apply

These are guidelines, not laws — user research always outranks them. If field data shows your users complete microtasks fine with a longer form, don't cut it blindly.
