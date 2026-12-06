# Shared Project State

**Project:** AI Workstations  
**Last updated:** 2026-12-06  
**Overall status:** Requirements and architecture documented; application implementation not started.

## Mission

Build a user-controlled, manually launched AI Workstation that coordinates multiple cloud and local AI agents. GitHub is the durable shared memory so agents can continue work from structured records instead of requiring conversational explanations.

## Non-negotiable constraints

- Manual start only. No Windows auto-start, scheduled tasks, unattended services, or silent background launch.
- Visible Pause, Resume, and Stop controls; Resume requires explicit user action.
- Permissions are deny-by-default, scoped, visible, and revocable.
- No secrets or sensitive personal information in this public repository.
- No destructive overwrite or conflicting agent writes without safe reconciliation.
- Report planned, attempted, tested, and verified work accurately.

## Current milestone

**Milestone:** Initialize the shared-memory records and define the implementation sequence.

## Verified completed

- GitHub project specification, architecture, decisions, and progress log exist.
- Shared-agent-memory design is documented in docs/SHARED-AGENT-MEMORY.md.
- Operational memory index, project-state snapshot, and initial task/event records are being initialized in this folder.

## Not implemented

- Desktop application or executable.
- Automated GitHub memory adapter.
- Agent authentication/registration workflow.
- Task leases/heartbeat and automated conflict resolution.
- Automated agent read-before-work/write-after-progress integration.
- Provider adapters and autonomous orchestration.

## Next actions

1. Choose application language and desktop framework.
2. Define lifecycle state machine and permission schema.
3. Define machine-readable task/event schemas.
4. Implement the provider-neutral shared-memory interface and GitHub adapter.
5. Add permission checks, conflict handling, sync status, and audit logging.
6. Connect agents one at a time and test read/write handoffs.
