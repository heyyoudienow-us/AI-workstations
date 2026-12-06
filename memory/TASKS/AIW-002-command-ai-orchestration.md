# AIW-002 — Command AI Multi-Agent Orchestration

**Status:** ready  
**Owner:** unassigned  
**Created:** 2026-12-06  
**Updated:** 2026-12-06  
**Priority:** high

## Goal

Build the local Command AI manager that can divide jobs into tasks and assign work to other AI agents, selecting team size and execution pattern based on job complexity and available capacity.

## Acceptance criteria

- [ ] Command AI can decompose a parent job into tasks with explicit acceptance criteria.
- [ ] Task dependencies are represented as a directed acyclic graph.
- [ ] Independent tasks can run in parallel; dependent tasks wait for prerequisites.
- [ ] Supports manager, worker/builder, verifier/reviewer, and fixer/corrector roles.
- [ ] Manager assigns tasks by capability, availability, quota, context limits, cost, permissions, deadline, and resource needs.
- [ ] Team size adapts from one agent to multiple/all eligible agents where useful.
- [ ] Concurrency, retry count, time, and cost are bounded and user-configurable.
- [ ] Each agent has explicit task/file ownership; conflicts are detected and safely reconciled.
- [ ] Worker completion triggers independent verification for tasks requiring review.
- [ ] Failed verification creates a bounded correction task and then re-verification.
- [ ] Completion and verification statuses are separate and evidence-backed.
- [ ] Agent failures, quota exhaustion, timeouts, and unavailability trigger safe re-planning or user escalation.
- [ ] All assignments, results, findings, corrections, and handoffs are written to shared memory.
- [ ] Pause/Resume/Stop and deny-by-default permissions apply to delegated tasks and external calls.

## Execution patterns

1. Single agent for small/simple work.
2. Worker plus verifier for normal work.
3. Parallel independent subtasks for large work.
4. Dependency pipeline for build -> review -> correction -> re-review.
5. Cooperative multi-agent work with explicit interfaces and non-overlapping ownership.
6. All-eligible-agent mode only when there is enough independent work and capacity.

## Constraints

- Manual-start-only application; no auto-start, scheduled task, unattended service, or silent background launch.
- The Command AI is the manager and permission enforcement point, not an unrestricted autonomous authority.
- Public GitHub memory contains no secrets or sensitive personal data.
- Never blindly overwrite shared state or working files.
- Keep audit evidence and distinguish attempted/tested/verified.

## Dependencies

- Application language/framework selection.
- Lifecycle and permission model.
- Shared-memory schemas and GitHub adapter.
- Agent/provider registry and capability/limit metadata.

## Current result

The orchestration architecture and role definitions are documented. No dispatcher, scheduler, or multi-agent execution engine exists yet.

## Next action

Define versioned job/task/agent/verification schemas and the provider-neutral agent adapter contract, then implement the scheduler after the permission and persistence foundations.
