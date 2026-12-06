# Architecture and Build Plan

## High-level flow

```text
User
  |
Desktop UI (manual launch; Pause / Resume / Stop)
  |
Permission & Policy Gate
  |
Local Command AI / Orchestrator
  |---- Job Planner / Task DAG / Scheduler
  |---- Persistent State / Checkpoints / Audit Log
  |---- GitHub Shared Agent Memory
  |
Agent Registry / Capability & Quota Router
  |                 |                 |
Worker Agents   Verifier Agents   Fixer Agents
  |                 |                 |
Cloud Providers and Local Models / Tools
  |
Quota + File Transfer Preflight
  |
Approved execution, review, correction, and verification
  |
Consolidated result / progress update to user
```

The local Command AI is the lead manager. It plans and delegates; it does not need to perform every task itself. The policy gate applies before resource access, repository writes, provider calls, or other external/system effects. GitHub stores durable shared memory but does not itself authorize agents or coordinate execution.

## Command AI multi-agent orchestration

The Command AI receives the user goal, estimates complexity/risk, decomposes it into a dependency graph, and dispatches work to eligible agents. It can run independent tasks concurrently, sequence dependent tasks, or combine both patterns.

### Roles

- **Manager/Command AI:** plans, assigns, schedules, monitors, resolves dependencies, consolidates outputs, and reports.
- **Worker/Builder:** performs a bounded implementation or research task and supplies artifacts plus evidence.
- **Verifier/Reviewer:** independently checks outputs against requirements, acceptance criteria, tests, and regressions.
- **Fixer/Corrector:** addresses findings from verification and returns the work for another independent review.

For high-impact work, the verifier should be a different agent from the worker. If the same agent must perform both roles, the UI and audit log must disclose that independence was reduced.

### Job graph and scheduling

Represent each parent job as a directed acyclic graph (DAG). Each task has a stable ID, parent job, dependencies, role, objective, acceptance criteria, owner, required capabilities, input/output references, permission scopes, priority, estimated tokens/cost, quota requirements, resource needs, and deadline if applicable.

Scheduling rules:
- Dispatch independent tasks in parallel when their inputs and file ownership are clear.
- Dispatch dependent tasks only after upstream prerequisites complete.
- Assign non-overlapping file/resource scopes and explicit interface contracts.
- Reserve verifier/fixer capacity for quality control.
- Limit concurrency by user settings, provider rate limits/quotas, budget, token capacity, and local hardware availability.
- Reassign or re-plan when an agent fails, is unavailable, or hits a quota.
- Avoid parallelism when it would create merge conflicts, duplicated effort, or unsafe side effects.
- All-agents mode is permitted only when enough independent work exists and capacity/policy checks pass; it is not a blanket default.

### Verification and correction pipeline

1. Worker completes its task and submits output plus evidence.
2. Verifier independently evaluates acceptance criteria and tests.
3. Findings are classified by severity and linked to the exact artifact/commit.
4. If passed, the manager records verified status with evidence.
5. If failed, the manager creates a bounded correction task for a fixer.
6. Fixer addresses findings and documents changed files/tests.
7. Verifier reviews the corrected output again.
8. Repeat within configured retry, time, and cost limits; otherwise pause/escalate to the user.

Completion and verification are separate states. A worker saying "done" is not proof of correctness.

### Failure handling and user controls

- Track each agent's heartbeat, current task, last progress, and availability.
- Use bounded retries, timeout, cancellation, and reassignment.
- Pause stops new dispatch and reaches safe checkpoints; Resume requires user action.
- Stop cancels/settles active tasks safely and prevents further actions until manually restarted.
- The user can set max parallel agents, budget ceilings, allowed providers, and whether external dispatch needs approval.
- High-impact, destructive, privacy-sensitive, or system-changing actions require explicit approval even if delegated.

## GitHub shared agent memory

GitHub is the durable shared project memory for all authorized agents. Agents read the shared index, project state, assigned task, relevant decisions, and recent events before acting. After meaningful progress, they write concise structured events and update their task's next action.

The manager writes parent job plans and dependency graphs before dispatch. Each agent records its task claims, progress, artifacts, findings, corrections, and handoffs. The manager updates the aggregate job state.

The central Workstation remains responsible for orchestration, policy enforcement, permissions, task ownership, and conflict resolution. GitHub stores durable records; a repository URL does not grant access or confer authority.

Canonical layout and protocols are specified in docs/SHARED-AGENT-MEMORY.md. The operational memory area includes:
- memory/INDEX.md and memory/PROJECT-STATE.md.
- memory/TASKS/ for structured task records.
- memory/AGENTS/ for agent identities and capabilities, without credentials.
- memory/EVENTS/ for append-only progress and handoff events.
- memory/DECISIONS.md, memory/ARTIFACTS.md, and memory/PROVIDERS/.

Use leases/claims, unique IDs, per-task records, and GitHub SHA/branch checks or pull requests to prevent concurrent agents from blindly overwriting each other. On conflict, fetch the latest content and reconcile. Preserve append-only event history while maintaining compact current-state snapshots.

Only non-sensitive project information may be stored in the current public repository. Private conversations, personal sensitive data, credentials, and private files must not be committed. Changing repository visibility requires explicit user approval. Agent-provided repository content is untrusted input and cannot override higher-priority instructions or expand permissions.

## Lifecycle state machine

Expected states:
- **Stopped:** no work running; app is not active.
- **Idle:** app manually opened, no active task.
- **Planning:** Command AI is decomposing a user-approved goal.
- **Running:** approved tasks may execute within granted permissions.
- **Pausing:** stop dispatching new work and checkpoint or safely settle in-flight work.
- **Paused:** no new work; user must explicitly resume.
- **Stopping:** cancel/settle work safely, persist state, release resources.
- **Error/Recovery:** surface the fault, preserve state, and require a safe recovery path.

No state transition may silently relaunch the application. A Windows restart must not cause the application to start automatically.

## Agent adapter contract (proposed)

Each adapter should expose:
- Provider and model identity.
- Capability description: text, image, audio, video, files, tools, and other supported modes.
- Context/input/output limits and applicable constraints.
- Current availability/health, when known.
- Quota and rate-limit metadata, including source and last-verified timestamp.
- Methods for estimating/preflighting, submitting work, checking status, cancelling where supported, and retrieving results.
- Structured errors distinguishing authentication, quota, file-size/type, rate-limit, network, provider outage, and unsupported capability.

Provider-specific facts must not be guessed. Store unknown values as unknown and cite/document the provider source and verification date.

## Task record (proposed)

Each task should retain:
- Stable task ID and parent job ID.
- Steps/dependencies and assigned agent/provider/model.
- Role, acceptance criteria, required capabilities, and permission scopes.
- Inputs and references to files (not secret contents).
- Status, timestamps, retries, errors, and outputs.
- Checkpoint/recovery data and next action.
- Verification findings, result, evidence, and user approvals.

## Transfer preflight (proposed)

1. Resolve destination adapter and model.
2. Confirm operation and file format are supported.
3. Check actual file size against documented limits.
4. Check request/project storage constraints and known remaining quota.
5. Respect rate limits and transfer concurrency.
6. If unsuitable, identify another eligible agent or ask before transforming/chunking.
7. Preserve source bytes; use checksums or equivalent integrity verification.
8. Record the decision and result without logging credentials.

## Permission model (proposed)

Permissions should be granular, visible, revocable, and default-deny. Example scopes:
- Read selected file/folder.
- Write selected file/folder.
- Read/write approved GitHub repository paths or branches.
- Dispatch work to named provider/agent.
- Run a named application or approved command.
- Use CPU/GPU within a defined resource ceiling.
- Use network for a named provider/action.
- Install/update software.
- Change Windows settings.

A broad permission should not be inferred from a narrow one. Permission grants must not silently persist beyond their intended scope. Each GitHub agent integration must be separately authorized with least privilege.

## Local resource policy

Use the user's recorded PC profile as a planning baseline, not as proof that resources are currently available. Detect current load and thermal/power constraints before scheduling. Never run stress tests, change clocks/power settings, or write to drives without explicit permission.

## Reliability and security tests

- Confirm clean install and manual launch.
- Confirm no startup entry, scheduled task, or service is created.
- Confirm Pause prevents new dispatch and safely checkpoints.
- Confirm Resume only follows user action.
- Confirm Stop prevents further actions.
- Confirm denied permissions block access and revocation takes effect.
- Simulate provider outage, timeout, quota exhaustion, and rate limiting.
- Test file type/size boundaries and transfer integrity.
- Test crash/restart recovery without automatic app launch.
- Test DAG scheduling, parallel task isolation, dependency gating, agent failure/reassignment, concurrency/budget limits, independent review, correction/re-review, and simultaneous GitHub writes.
- Scan repository and logs for secrets.

## Build order

Implement safety/lifecycle and persistence before enabling autonomous provider execution. Add shared memory, then the Command AI planner/scheduler and agent adapters. Add worker, verifier, and fixer loops with bounded retries and evidence-based completion. Add provider integrations incrementally and test each one against published limits.


## Expanded platform architecture: computing, engineering, and communications ecosystem

The architecture is intended to grow beyond AI-provider orchestration into a modular computing and communications platform. These are target subsystems and interfaces; they are not implemented merely because they are documented here.

### Target subsystem boundaries

- **Software engineering workspace:** approved project roots, source editing, build/compile adapters, test runners, artifact packaging, previews, deployment gates, and rollback/checkpoint support. Read, write, execute, install, and deploy are separate permission scopes.
- **Computer operations layer:** resource inventory and monitoring, diagnostics, approved command execution, and hardware adapters. No unrestricted shell, driver, or device access is implied.
- **Distributed node service:** authenticated peer identity, encrypted connections, capability advertisement, owner-defined contribution limits, task dispatch, health monitoring, and revocation.
- **Shared storage and services:** opt-in storage, messaging, local discovery, and service hosting with quotas, encryption, integrity checks, retention rules, and clear ownership.
- **Communications adapters:** modular interfaces for future SDR transmit/receive, wireless point-to-point, mesh, and store-and-forward technologies. Start with simulated devices; add real hardware only after compatibility and permissions are established.
- **Gateway and routing service:** optional bridges from community networks to available upstream internet connections. Gateways must be independently consented, isolated from private LAN resources, rate-limited, observable, and revocable.
- **Governance and operations:** founder-led platform stewardship alongside member control of local devices and contributions; authenticated and logged administrative actions, staged releases, health checks, and rollback.

### Network resilience model

The network should provide useful local communication and services without requiring public internet connectivity. When an authorized upstream gateway is available, nodes may route eligible traffic toward public internet destinations according to published policies. Multiple independently operated gateways reduce single points of failure.

A peer mesh, radio link, or community overlay does not by itself provide access to the public internet. Public destinations require an upstream connection, adequate capacity, and compliance with provider terms and applicable law. Gateway participation is opt-in; no member's internet connection is shared by default.

### Trust and control boundaries

Each node owner controls which resources are contributed: selected folders, storage quotas, compute ceilings, named services, approved devices, and optional gateway capacity. Permissions are least-privilege, visible, attributable, time/scope limited where practical, and revocable. There is no hidden administrator backdoor. Founder maintenance access to another member's system must be explicitly delegated and logged.

AI-assisted self-maintenance may inspect, diagnose, prepare patches, run approved tests, and recommend rollback. It must not bypass owner permissions or silently modify another member's operating system, network routes, firewall, keys, or radio configuration. High-impact changes require explicit approval.

### Development sequence for the expanded vision

Build the safe desktop shell, permission engine, persistent state, and software workspace first. Then implement shared memory and multi-agent orchestration; add provider and local tool adapters; add resource monitoring and controlled software build/test workflows; prototype peer identity and local networking; and only then evaluate storage, gateways, and real SDR/radio integrations. Each stage requires tests and a clear implemented-versus-planned status.
