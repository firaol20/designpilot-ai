# Design Brief — SaaS Analytics Dashboard

> Benchmark task: *"Create an analytics dashboard for a project management SaaS."*
> Condition: **with DesignPilot skill**.

## Objective

Analytics dashboard for "Taskflow", a project-management SaaS. KPIs (active users, tasks completed, team velocity), trend chart, recent activity, team member status.

## Users

- **Primary user:** Engineering manager or team lead checking team health — daily standup context, glances frequently.
- **Context:** Desktop browser, second monitor; wants answers in seconds, not exploration.
- **User goal:** "Is my team on track?" answered in <5 seconds.

## Primary Goal

Surface the 3–4 numbers that matter, show trend direction, and let the user drill into activity/team detail without losing context.

## Scope

**In scope:** Sidebar nav, KPI strip (4 metrics with deltas), trend chart (CSS/SVG, labeled), activity feed, team status list, loading skeleton states, responsive down to 768px.

**Out of scope:** Real data, date-range picker logic, drill-down pages, notifications system.

## Key Interactions

| Action | Trigger | Feedback |
|---|---|---|
| Change period | Period tabs (7d/30d/90d) | KPIs + chart update (mock) |
| View activity item | Click feed row | Row highlight/detail expand |
| Filter team status | Status filter | List filters |

## Information Priority

1. KPI strip — the headline numbers with trend direction
2. Trend chart — is it going up or down
3. Activity feed — what's happening now
4. Team status — who needs attention

## Constraints

- Desktop-first, usable at 768px.
- Single-file HTML/CSS/JS, mock data.
- Chart must be labeled and honest (not decorative).

## Success Criteria

- [ ] KPIs answer "how are we doing" instantly
- [ ] Chart readable: axes/labels, trend visible
- [ ] Activity + team panels scannable
- [ ] Per-panel loading/empty states present
- [ ] SaaS conventions: sidebar, density appropriate for B2B
- [ ] Distinctive identity — not generic gradient dashboard
- [ ] AA contrast, keyboard nav, semantic structure

## Assumptions

- Light theme is appropriate for B2B SaaS (long-session, documentation-adjacent).
- Team has ~8 members; activity feed ~10 items.
- Mock data only; interactions can be cosmetic where noted.
