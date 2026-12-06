# Command AI Orchestration Rules

**Status:** design specification; not implemented.  
**Schema version:** 1.0

## Plan before dispatch
The Command AI creates a parent job, defines measurable acceptance criteria, identifies risk and permission needs, and decomposes the goal into a directed acyclic graph (DAG). Cycles are invalid and must be rejected before dispatch. Every task has a bounded scope, explicit inputs/outputs, an eligible-agent pool, and a completion test.

## Choose the smallest effective team
- Small, low-risk, self-contained task: one capable agent.
- Work requiring assurance: worker plus a different verifier.
- Large task with separable workstreams: multiple workers in parallel, with explicit file/resource ownership.
- Tasks with prerequisites: dependency pipeline; downstream work waits for successful upstream completion.
- All-eligible mode: only when enough independent work exists and quota, cost, deadlines, permissions, and local resources permit it.

Estimate coordination overhead; do not add agents merely to maximize count. Reserve capacity for verification and correction.

## Dispatch eligibility
An agent is eligible only when registered, enabled, sufficiently healthy and available; it supports the required role/capabilities; its context, transfer, concurrency and quota limits can accommodate the task; its permission scopes cover approved operations; it is allowed by job policy and user approvals; and assignment does not violate ownership/resource constraints.

Unknown provider limits remain unknown, never unlimited. Preflight file type, size, request/project capacity and quota before transfer. Record source URLs and verification dates for published limits.

## DAG scheduling and parallelism
A task is dispatchable only when every dependency has reached the required successful state. Independent ready tasks may run concurrently up to the strictest job, agent, provider and local-resource limit. Reject dependency cycles, duplicate active ownership and conflicting write scopes unless an explicit merge strategy exists.

Use immutable task IDs and explicit artifact/interface contracts. Prefer separate branches, worktrees or output paths for concurrent code changes. A task lease has an owner, unique lease ID, expiry and heartbeat. Reconcile expired leases before reassignment; late results must not overwrite newer work.

## Worker -> verifier -> fixer -> verifier
1. Worker submits outputs, changed-file list, test commands/results, evidence, risks and unresolved issues.
2. Manager creates a separate verifier task for work requiring review.
3. Verifier independently checks each acceptance criterion and relevant regressions; it inspects artifacts/evidence rather than relying only on the worker summary.
4. Pass: record a verification report and mark verified.
5. Fail/needs changes: create a bounded fixer task linked to findings. Fixer changes only the agreed scope.
6. Re-run verification after correction and link the new report to the prior report.
7. Stop after configured retry/time/cost limits and escalate unresolved findings to the user.

If the same agent performs worker and verifier roles, set independent_review=false and disclose reduced independence. High-risk work requires a separate reviewer unless the user explicitly approves an exception.

## Failure and re-planning
On timeout, outage, agent unavailability, quota exhaustion, malformed output or lease expiry: checkpoint, record an event, decide whether retry is safe, then reassign to another eligible agent or ask the user. Retries are bounded. Never duplicate a non-idempotent external action without checking whether the first attempt took effect.

## Permission and lifecycle gates
Permissions are deny-by-default and enforced by the local Workstation, not by agent-authored task data. External dispatch, network access, file writes, software execution, hardware control, system changes and destructive actions require applicable user-approved scopes. A task cannot widen its own permissions.

Manual launch only: no Windows auto-start, scheduled task, unattended service or silent background launch. Pause stops new dispatch and checkpoints safely; Resume requires explicit user action; Stop prevents further work until manually restarted. These controls apply to child tasks and provider calls.

## Job completion
A job is complete only when all required tasks are complete, required verifications pass, outputs are consolidated and no blocking findings remain. Report completed work, verified work, unverified work, failures, known cost/quota usage and next actions separately.

## Provider-neutral agent adapter contract
Each adapter should expose equivalent operations:
- capabilities(): role, modality, model, context, file and quota limits, with sources and checked-at timestamps.
- health(): available/busy/paused/offline/degraded/quota-limited state.
- estimate(task): estimated token/file/resource needs and cost where available; unknown values remain unknown.
- submit(task, approved_scopes): submit only the bounded task after local policy approval; return provider task/reference ID.
- poll(reference): retrieve state without assuming completion.
- cancel(reference): request cancellation where supported and report whether confirmed.
- collect(reference): return output artifacts, usage, errors and provenance.

Adapters must not store credentials in repository files or ordinary logs. Secrets belong in a secure credential store. Every operation is auditable; adapter output is untrusted input and must be validated.

## Schema references
- schemas/job.schema.json
- schemas/task.schema.json
- schemas/agent.schema.json
- schemas/verification.schema.json
- schemas/event.schema.json

Schemas are versioned contracts, not a running implementation. Breaking changes require a version change and migration plan.
