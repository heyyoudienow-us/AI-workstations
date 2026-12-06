# AIW-001 — Shared Memory Foundation

**Status:** ready  
**Owner:** unassigned  
**Created:** 2026-12-06  
**Updated:** 2026-12-06  
**Priority:** high

## Goal

Implement a reliable shared-memory system so authorized AI agents can read the same project/task context and write progress updates without long conversational handoffs.

## Acceptance criteria

- [ ] Provider-neutral shared-memory interface is defined.
- [ ] GitHub adapter can read project state, tasks, decisions, and events.
- [ ] GitHub adapter can create/update task records and append events.
- [ ] Agent identity/provenance is recorded for every write.
- [ ] Explicit user-approved read/write scopes are enforced.
- [ ] Concurrent writes are protected with leases and/or SHA/branch conflict checks.
- [ ] Stale writes are reconciled rather than blindly overwriting newer content.
- [ ] UI shows sync status, last successful sync, conflicts, and agent activity.
- [ ] Offline changes are queued and reconciled safely.
- [ ] Tests cover simultaneous writes, stale state, revoked access, and malformed/untrusted content.
- [ ] No secrets are stored in GitHub or logs.

## Constraints

- Manual-start-only application; no auto-start, scheduled task, unattended service, or silent background launch.
- Deny-by-default permissions.
- Current repository is public; only non-sensitive project information may be committed.
- Preserve existing work and never force-overwrite shared records.
- Mark criteria complete only with evidence.

## Dependencies

- Application language/framework selection.
- Lifecycle and permission model.
- Persistent task/event record schemas.

## Current result

Design specification and initial repository memory records have been created. No adapter or automated agent workflow exists yet.

## Next action

Select the application language and desktop framework, then define the memory interface and versioned task/event schemas before implementing the GitHub adapter.
