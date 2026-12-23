# Interaction Design — the 5 Dimensions

Interaction design is the design of the interaction between users and a product. It overlaps heavily with UX design but focuses specifically on the moment-to-moment exchange: what the user does, what the system shows, and how they loop.

## The 5 dimensions

Every interaction touches all five. Audit a design against each:

1. **Words** — Labels, instructions, error messages, button text. Meaningful and simple; enough to communicate, not so much it overwhelms or slows the user.
2. **Visual representations** — Images, typography, icons that users interact with. They supplement words; images carry story-level meaning for visually-oriented users.
3. **Physical objects or space** — *What* the user touches (mouse, finger, stylus) and *where* (desk vs. crowded train). Space is context: it constrains input precision, session length, and attention. This is why mobile and desktop interactions differ fundamentally, not just in layout.
4. **Time** — Media that changes over time (animation, video, sound) plus *how much time* the user spends. Can users track progress? Resume later? Time-starved users need respect for their clock.
5. **Behavior** — The mechanism itself: how users perform actions, how the product responds, and the emotional feedback loop. The dimension that exposes whether the other four actually work together.

## Questions interaction designers ask

Use these as a review checklist for any interactive element:

- What can users do with their input device (mouse, finger, stylus) to interact directly?
- Does the appearance (color, shape, size) give clues about how it functions?
- Do error messages explain *why* the error occurred or how to fix it?
- What feedback does the user get after an action — and is it timely?
- Are familiar/standard formats used? (Standards buy learnability for free.)

## Timing matters at millisecond scale

Animation timing tuned to human cognition produces flow; off by a few hundred milliseconds it produces friction. Feedback must arrive within the perception window (~100ms for acknowledgment). See `patterns/microinteractions.md` for durations and easing rules.

## Scope note

In small teams one person covers all of this; in large orgs interaction design sits between UX research and visual design. For DesignPilot's purposes, treat these five dimensions as the lens for the Implement/Verify stages — every interactive element should be defensible across all five.
