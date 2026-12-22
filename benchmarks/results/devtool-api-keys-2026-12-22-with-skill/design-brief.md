# Design Brief — DevTools API Keys Settings

> Benchmark task: *"Create a settings page for managing API keys in a developer tool."*
> Condition: **with DesignPilot skill**.

## Objective

Settings page for managing API keys in a developer tool (CI/CD platform "Deploybase"). List keys with metadata, create new keys (secret shown once), revoke keys safely.

## Users

- **Primary user:** Developer/DevOps engineer managing credentials — high expertise, dense-information tolerance, keyboard-friendly preference.
- **Context:** Desktop web, possibly alongside docs/terminal; security-conscious; visits rarely but needs precision when here.
- **User goal:** Create a key quickly, or audit/revoke existing keys without mistakes.

## Primary Goal

Let developers manage API keys safely: create (with one-time secret reveal), identify, scope-check, and revoke — with zero ambiguity about consequences.

## Scope

**In scope:** Key list (name, prefix, created, last used, scopes), create-key modal with one-time secret display, revoke confirmation, scope badges, empty state.

**Out of scope:** OAuth flows, IP allowlists UI, usage analytics per key, key rotation automation.

## Key Interactions

| Action | Trigger | Feedback |
|---|---|---|
| Create key | "New key" button | Modal → name+scopes → secret shown once with copy |
| Copy secret | Copy button | "Copied" confirmation |
| Revoke key | Row action → confirm | Destructive confirm dialog explaining impact |
| Filter by status | Status tabs/chips | List filters |

## Information Priority

1. Key inventory (what exists, what's active)
2. Create flow (the primary task)
3. Revoke safety (consequences explicit)

## Constraints

- Developer-tool conventions: dark-first, monospace for keys, dense but readable.
- Security UX: full secret shown exactly once; revoke consequences explicit.
- Single-file HTML/CSS/JS; mock data.

## Success Criteria

- [ ] Key table scannable: prefix, name, scopes, dates, status
- [ ] Create → secret reveal → copy works end-to-end
- [ ] Revoke requires explicit confirmation naming the key
- [ ] Dark theme is primary and polished; light theme readable
- [ ] Contrast AA; keyboard navigable; focus visible
- [ ] Density appropriate for developer tools (not consumer spacing)

## Assumptions

- Keys have scopes (read:deployments, write:releases, admin) shown as badges.
- "Last used" may be "Never" for unused keys.
- Single environment (production) — environment picker out of scope.
