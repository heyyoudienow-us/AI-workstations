# AIW-002 — Command AI Multi-Agent Orchestration

**Status:** design specified; implementation not started  
**Owner:** unassigned  
**Created:** 2026-12-06  
**Updated:** 2026-12-06  
**Priority:** high

## Goal
Build the local Command AI manager that divides jobs into tasks and assigns work to other AI agents, selecting team size and execution pattern based on job complexity and available capacity.

## Acceptance criteria
- [ ] Decompose a parent job into tasks with explicit acceptance criteria.
- [ ] Represent dependencies as a directed acyclic graph; reject cycles.
- [ ] Run independent tasks in parallel and wait for prerequisites on dependent tasks.
- [ ] Support manager, worker/builder, verifier/reviewer, and fixer/corrector roles.
- [ ] Assign by capability, availability, quota, context/transfer limits, cost, permissions, deadline, and resource needs.
- [ ] Adapt team size from one agent to multiple/all eligible agents where useful.
- [ ] Bound concurrency, retries, time, and cost.
- [ ] Enforce task/file ownership and safely reconcile conflicts.
- [ ] Independently verify required worker outputs; create bounded correction tasks after failed reviews and re-verify.
- [ ] Keep completion and verification statuses separate and evidence-backed.
- [ ] Re-plan or escalate on failures, quota exhaustion, timeouts, or agent unavailability.
- [ ] Log assignments, results, findings, corrections, and handoffs in shared memory.
- [ ] Enforce Pause/Resume/Stop and deny-by-default permissions across delegated tasks and external calls.

## Execution patterns
1. Single agent for small/simple work.
2. Worker plus verifier for normal work.
3. Parallel independent subtasks for large work.
4. Dependency pipeline for build -> review -> correction -> re-review.
5. Cooperative work with explicit interfaces and non-overlapping ownership.
6. All-eligible-agent mode only when there is enough independent work and capacity.

## Schema and rules created
- schemas/job.schema.json — parent job, team policy, approval gates, execution limits.
- schemas/task.schema.json — task scope, role, dependencies, ownership, lease, evidence, and status.
- schemas/agent.schema.json — agent registry, capabilities, permissions, health, and provider limits.
- schemas/verification.schema.json — independent review, per-criterion results, findings, and re-review linkage.
- schemas/event.schema.json — auditable job/task/permission/verification lifecycle events.
- docs/ORCHESTRATION-RULES.md — DAG scheduling, team sizing, eligibility, verification loop, failure handling, safety gates, and provider-neutral adapter contract.

## Constraints
- Manual-start-only application; no auto-start, scheduled task, unattended service, or silent background launch.
- Command AI is manager/dispatcher, not an unrestricted authority.
- Public GitHub memory contains no secrets or sensitive personal data.
- Never blindly overwrite shared state or working files.
- Distinguish attempted, tested, completed, and verified.

## Dependencies
- Application language/framework selection.
- Lifecycle and permission model.
- Persistent state and GitHub shared-memory adapter.
- Agent/provider registry and capability/limit metadata.

## Current result
The orchestration design and initial JSON Schema contracts are committed. They are documentation/data contracts only: no schema validator, dispatcher, DAG scheduler, provider adapter, or multi-agent execution engine exists yet.

## Next action
Choose the desktop application language/framework, then implement lifecycle/permission enforcement and persistent task storage before enabling external agent dispatch.
