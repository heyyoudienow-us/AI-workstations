# Shared Project State

**Project:** AI Workstations  
**Last updated:** 2026-12-06  
**Overall status:** Requirements and architecture documented; application implementation not started.

## Mission

Build a user-controlled, manually launched AI Workstation. Its local Command AI manages cloud and local agents, delegates jobs according to task size, coordinates independent and dependent work, and uses GitHub as durable shared memory.

## Non-negotiable constraints

- Manual start only. No Windows auto-start, scheduled tasks, unattended services, or silent background launch.
- Visible Pause, Resume, and Stop controls; Resume requires explicit user action.
- Permissions are deny-by-default, scoped, visible, and revocable.
- No secrets or sensitive personal information in this public repository.
- No destructive overwrite or conflicting agent writes without safe reconciliation.
- Report planned, attempted, tested, and verified work accurately.

## Multi-agent operating model

- **Command AI / Manager:** breaks the user's goal into a dependency graph, chooses the team size, assigns tasks, monitors progress, and combines results.
- **Worker / Builder:** performs scoped tasks and supplies artifacts plus evidence.
- **Verifier / Reviewer:** independently checks requirements, correctness, tests, and regressions.
- **Fixer / Corrector:** addresses review findings and returns work for re-verification.

Team size is adaptive: one agent for small tasks; worker plus verifier for ordinary tasks; several agents for independent parallel work; all eligible agents only when the job can be safely partitioned and capacity allows. Dependent tasks wait for their prerequisites. Concurrency, cost, quota, retry, and hardware limits apply.

## Current milestone

**Milestone:** Define and initialize shared memory and multi-agent orchestration requirements.

## Verified completed

- GitHub project specification, architecture, decisions, and progress log exist.
- Shared-agent-memory design and initial operational records exist.
- Command AI delegation, worker/verifier/fixer roles, parallel scheduling, dependency graphs, and correction/re-verification loop are documented.

## Not implemented

- Desktop application or executable.
- Automated GitHub memory adapter.
- Agent authentication/registration workflow.
- Task leases/heartbeat and automated conflict resolution.
- Command AI task planner, DAG scheduler, dispatcher, and concurrency controls.
- Automated worker/verifier/fixer execution and review loop.
- Provider adapters and autonomous orchestration.

## Next actions

1. Choose application language and desktop framework.
2. Define lifecycle, permission, agent, job, task, event, and verification schemas.
3. Implement persistent task state and GitHub shared-memory adapter.
4. Build Command AI planner/dispatcher and bounded DAG scheduler.
5. Add worker, verifier, and fixer adapters with re-verification.
6. Connect agents one at a time and test safe parallel handoffs.
