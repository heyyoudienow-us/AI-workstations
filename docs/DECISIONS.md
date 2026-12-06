# Design Decisions

## D-001 — Manual launch only
The application is manually launched. It must not register Windows startup entries, Startup-folder shortcuts, scheduled tasks, unattended services, or silent background auto-launch. Do not relax this without the user's explicit approval.

## D-002 — Deny-by-default permissions
Access to drives/files, software execution, hardware resources, network operations, and system changes requires explicit, visible, revocable permission. A permission for one action does not imply permission for another.

## D-003 — Visible pause, resume, and stop
Pause prevents new work and reaches a safe checkpoint. Resume requires a deliberate user action. Stop ends work safely and prevents further actions until manually restarted.

## D-004 — Durable continuity
Preserve project specifications, decisions, task progress, drafts, outputs, and verified checkpoints so work can resume across sessions and provider/tool changes.

## D-005 — Provider limits are first-class data
Track token/context limits, supported modalities and file types, file-size limits, per-request/project storage, rate/transfer limits, and published daily/monthly quotas. Record source and last verification date. Unknown limits remain unknown, never guessed.

## D-006 — Safe transfer and integrity
Preflight every transfer. Do not silently bypass provider restrictions. Chunking/compression requires approval where appropriate and must preserve meaning and integrity. Verify transferred data.

## D-007 — Hardware-aware, not hardware-autonomous
Use the recorded PC profile for planning, but do not access/control devices or alter performance settings without permission. Recheck hardware before sensitive operations.

## D-008 — Secrets stay out of Git
Never commit API keys, passwords, access tokens, cookies, or private credentials. Use secure credential storage and redact secrets from logs.

## D-009 — Verified status only
Mark work as planned, in progress, tested, or verified. Never report builds, transfers, backups, or system actions as successful without checking their result.

## D-010 — Preserve existing work
Inspect before modifying. Preserve working configurations and drafts. Destructive changes require explicit approval and a recoverable backup where feasible.

## D-011 — GitHub is shared memory for authorized agents
GitHub is the durable shared project memory. Every connected agent must read the current project state and relevant task/decision records before working, then write concise structured progress, evidence, blockers, and next actions. The Workstation remains the orchestrator and permission authority. Each agent requires separately authorized least-privilege access. Use task ownership leases, append-only events, and conflict-safe writes. Public repository data must not contain secrets or sensitive personal information. This is an architectural requirement; the adapter and automated workflow are not implemented yet.

## D-012 — Local Command AI delegates multi-agent work
The local Command AI is the lead planner and dispatcher. It decomposes jobs into dependency-linked tasks and assigns eligible agents according to capability, availability, context/quota, cost, deadline, permissions, and local resource constraints. It can run independent tasks in parallel or sequence dependent tasks. All-agents mode is used only when useful work can be safely partitioned; concurrency is bounded and user-configurable.

## D-013 — Separate worker, verifier, and fixer roles
Workers produce deliverables and evidence; verifiers independently check acceptance criteria; fixers address review findings; corrected work returns for re-verification. Completion and verification are separate statuses. For important work, verification should be performed by a different agent; any reduced independence must be disclosed.

## D-014 — Evidence-based scheduling and bounded retries
The manager tracks task ownership, dependencies, agent health, progress, quotas, and failures. Retries, time, cost, and parallelism are bounded. If work cannot be safely partitioned or verified, the manager uses fewer agents or escalates to the user.
