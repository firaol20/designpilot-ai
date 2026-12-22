# Design Brief — Mobile Banking Dashboard

> Benchmark task: *"Create a modern financial dashboard for a mobile banking application, with transaction history, spending analytics, account balance, and responsive layouts."*
> Condition: **with DesignPilot skill loaded**.

## Objective

Design and implement the primary dashboard screen of a mobile banking app — the screen a user sees most often — that presents account balance, recent transactions, and spending analytics clearly enough to check at a glance.

## Users

- **Primary user:** Retail banking customer, 25–55, checking finances casually several times a day on their phone.
- **Context of use:** Mobile, one-handed, often in motion or distracted; sessions are seconds-long glances, not deep work.
- **User goal:** Answer "how much do I have and where did it go?" in under 5 seconds.

## Primary Goal

Let the user grasp their current balance and recent spending at a glance, with a clear path to view full transaction history.

## Scope

**In scope:**
- Account balance display with hide/show toggle
- Quick actions (send, request, top-up)
- Spending analytics summary (this month vs last)
- Recent transaction list (5–7 items)
- Bottom tab navigation (Home, Cards, Analytics, Profile)
- Responsive behavior from 320px to desktop widths

**Out of scope:**
- Login/onboarding flows, card management screens, settings, real backend integration, transfer flows

## Key Interactions

| Action | Trigger | Feedback |
|---|---|---|
| View balance | Screen load | Balance card prominent at top |
| Hide/show balance | Eye icon tap | Balance masks/unmasks with animation |
| Send money | Quick action tap | Visual press feedback (navigation out of scope) |
| View transaction | Row tap | Row highlight; detail view out of scope |
| Switch tabs | Bottom nav tap | Active state indicator |

## Information Priority

1. Account balance (the answer to "how much do I have")
2. Recent transactions (the answer to "where did it go")
3. Spending analytics summary (the "am I on track" signal)
4. Quick actions (the "what can I do" shortcuts)

## Constraints

- **Technical:** Single-file HTML/CSS/JS implementation for benchmark portability; mock data; no external dependencies.
- **Design:** Mobile-first (~375px); platform-agnostic banking conventions; fintech color system from `knowledge/color-systems/fintech.md`.
- **Content:** Mock transactions across categories (groceries, transport, dining, income, utilities).

## Success Criteria

- [ ] Balance readable in <2 seconds at arm's length
- [ ] Balance masking works and is discoverable
- [ ] Transactions scannable: amount, merchant, category, date
- [ ] Spending summary communicates trend without a chart library
- [ ] Works at 320px–1440px without horizontal scroll
- [ ] Touch targets ≥44px; contrast AA minimum
- [ ] All interactive elements keyboard-operable

## Assumptions

- Single currency (USD) — multi-currency is out of scope.
- English locale only.
- "Analytics" tab shows a summary card on dashboard; full analytics screen is out of scope.
- No biometric/PIN re-auth for balance viewing.
