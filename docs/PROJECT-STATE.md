# AI Workstation — Project State

**Updated:** 2026-12-06  
**Repository:** heyyoudienow-us/AI-workstations  
**Default branch:** main  
**Status:** Requirements, architecture, shared memory, orchestration design, and initial schemas documented. Application implementation is not yet present in this repository.

## Mission
Create one central AI manager that coordinates cloud AI providers and local agents, routes work intelligently, tracks provider capabilities and limits, manages local resources with explicit permission, and preserves progress across sessions. All authorized agents use common shared memory and can be assigned independent or dependent tasks by the local Command AI.

## User's explicit requirements
- The app is started manually only.
- Do not auto-start with Windows, create scheduled tasks, install an unattended background service, or silently launch.
- Retain workstation specifications, project context, and task progress.
- Provide explicit pause/resume/stop controls.
- Provide explicit on/off permissions for hard drives, software, hardware, and resource access.
- Continue from existing drafts and checkpoints when tools/providers become available.
- Log the AI Workstation project's requirements, design, decisions, and build progress in this GitHub repository.
- Track provider-specific token/context limits and file-transfer constraints, including supported types, max sizes, per-request/project storage, transfer/rate limits, and published daily/monthly quotas.
- Validate before transfers; select an eligible alternative agent or safe chunking/compression when permitted; verify integrity.
- **Shared agent memory:** GitHub is durable common project memory. Agents read current state, assigned task, relevant decisions, and recent events before working; they write structured progress, results, blockers, verification evidence, and next actions afterward.
- **Command AI delegation:** local Command AI plans jobs, breaks them into dependency-linked tasks, assigns eligible agents, runs independent work in parallel when safe, sequences dependent work, and coordinates results.
- **Quality loop:** worker agents create, verifier agents independently check, and fixer agents correct findings. Corrected work is sent back for re-verification. Completion is not the same as verification.
- **Adaptive team size:** use one, two, or all eligible agents according to job size, task independence, risk, cost, quota, deadlines, and available resources. Do not add agents where coordination overhead or conflicts outweigh benefit.

## Hardware profile
| Item | Recorded value |
|---|---|
| Operating system | Windows 11 build 26300.10075 |
| CPU | Intel Core i9-9900K, 8C/16T, 3.6 GHz base / up to 5.0 GHz |
| GPU | NVIDIA GeForce RTX 3060 12 GB |
| RAM | 31.9 GB installed; 2×16 GB Corsair CMW32GX4M2C3200C16 @ 3200 MT/s confirmed |
| Motherboard | ASUS PRIME Z390-A |
| Display | 67-inch 4K 120 Hz TV |
Potential additional 2×8 GB modules are uncertain. Recheck live specs before hardware-specific tuning or changes.

## Core functional requirements
### AI coordination
- One central task manager.
- Multiple provider and local-agent adapters behind a consistent interface.
- Model capability registry and agent selection.
- Task decomposition, dependencies, routing, retries, handoffs, and result aggregation.
- User-visible status for every task and agent.

### Shared agent memory
- GitHub is durable shared source of truth for project/task memory.
- Agents identify themselves and read shared index, project state, task record, relevant decisions, and recent events before starting.
- Agents write concise structured updates at task claim, milestones, blockers, file changes, completion, and verification.
- Task records include owner, status, scope, dependencies, permissions, outputs, evidence, blockers, and exact next action.
- Preserve append-only event history; maintain compact current-state snapshots.
- Use task leases, unique event IDs, branch/SHA checks, and conflict reconciliation to prevent overwrites.
- Every agent needs separately authorized least-privilege GitHub access; Workstation remains policy/permission authority.
- Public repository data must not include secrets, private conversation history, sensitive personal information, or private files.
- Full design: docs/SHARED-AGENT-MEMORY.md.

### Command AI multi-agent orchestration
- Local Command AI is manager and dispatcher.
- Decompose parent jobs into a directed acyclic graph of tasks with dependencies and acceptance criteria.
- Assign independent tasks in parallel; wait for upstream outputs before dependent tasks.
- Support worker/builder, independent verifier/reviewer, and fixer/corrector roles.
- Re-review corrected outputs; record evidence and separate completion from verification.
- Adapt team size from one agent to all eligible agents based on job size, independence, capability, quota, cost, risk, deadline, and hardware limits.
- Bound concurrency, retries, time, and cost; allow user-defined limits and approval requirements.
- Keep clear file ownership and interface contracts to prevent conflicting edits.
- Track assignments, agent health, task dependencies, progress, blockers, and aggregate job status.
- Rules: docs/ORCHESTRATION-RULES.md. Contracts: schemas/.

### Provider limits and file handling
Maintain provider/model-specific records for context and token limits, modalities, supported file formats, maximum upload/download sizes, per-request/project storage, rate/transfer limits, and published daily/monthly quotas. Unknown limits remain unknown. Track source URLs and last-verified dates.

Before transfer: identify destination and operation; validate type/size/capacity/quota; choose an eligible alternative or approved safe chunking/compression if blocked; preserve originals and verify integrity; log outcome without secrets.

### Local control and safety
- Manual launch only.
- Permissions deny-by-default and revocable.
- Separate controls for drive/file access, software execution, CPU, GPU, RAM, network, and system changes.
- Pause stops new work and checkpoints active work safely.
- Resume requires user action.
- Stop prevents further work until manual restart.
- Destructive or external actions require informed approval.
- No credentials in Git or ordinary logs.

### Continuity
Persistent project/task records, checkpoints, recovery, and exact next actions. Do not discard or overwrite working drafts/configurations without approval.

## Proposed modules
1. Desktop shell and lifecycle controller.
2. Permission/policy engine.
3. Provider/model registry and adapters.
4. Local Command AI planner, task DAG, dispatcher, and scheduler.
5. Worker/verifier/fixer orchestration and result aggregation.
6. Quota and transfer preflight service.
7. Local resource monitor/scheduler.
8. Persistent state/checkpoint store.
9. GitHub shared-memory adapter and synchronization/conflict manager.
10. Audit/progress logger.
11. Secure configuration and secret handling.

These are design boundaries, not existing code.

## Current implementation facts
- GitHub repository is accessible to the connected GitHub integration.
- Shared-agent-memory and multi-agent orchestration designs are documented.
- Initial operational shared-memory records and version 1.0 JSON Schema contracts exist.
- No schema validator, GitHub adapter, automated agent read/write workflow, Command AI dispatcher, task scheduler, agent authentication/leases, or synchronization UI has been implemented yet.
- Initial Stage 1 desktop-shell source code has been committed under app/ with a manual Windows launcher, local SQLite task/state persistence, and a persistence unit test.
- The desktop source has not yet been run or tested on the user's Windows PC; no working executable is claimed.
- AI providers, agent execution, GitHub synchronization inside the app, permission engine, and hardware control are not implemented.
- Documentation changes do not install software or change Windows configuration.
- No new agent access or permissions were granted by these documentation changes.

## Next build milestones
1. Select application language and desktop framework.
2. Define and implement lifecycle state machine and permission schema.
3. Implement schema validation and persistent task/checkpoint storage.
4. Implement GitHub shared-memory adapter and safe synchronization.
5. Implement local Command AI planner, dispatcher, and bounded scheduler.
6. Add worker, verifier, and fixer roles with independent review/re-verification.
7. Add provider registry and adapters incrementally.
8. Implement transfer preflight, quotas, fallback, and integrity verification.
9. Add local resource controls, audit UI, and tests.
10. Package and verify that installation/updates never create auto-start behavior.


## Expanded project definition and long-term scope

The agreed overall project definition is an **AI-powered, self-developing computing and communications ecosystem**. It is broader than a desktop assistant, coding agent, or AI provider router.

Long-term capability domains:

1. **Software creation and lifecycle:** create, read, edit, build, compile, test, package, install, deploy, maintain, and repair software in user-approved drives and workspaces. Installation, execution, deployment, destructive edits, and system changes require appropriate scoped permission and approval.
2. **AI research and engineering teams:** coordinate specialist agents for research, design, implementation, independent verification, correction, and re-verification.
3. **Local computer and hardware management:** inspect, monitor, diagnose, and operate explicitly authorized computer resources and connected hardware through audited interfaces.
4. **Distributed computing and storage:** allow participating nodes to opt in to defined compute, storage, and service contributions with owner-set limits and revocation.
5. **Communications systems:** develop and integrate future SDR transmit/receive, wireless, mesh, and store-and-forward capabilities, subject to hardware compatibility and legal authorization.
6. **Community network infrastructure:** connect trusted peers first, then regional pilots and possible public participation, with multiple independent gateways and local services that can continue during upstream outages.
7. **Resilient internet access:** provide routes to public internet destinations through available, independently operated upstream gateways. A mesh or radio link alone does not create public internet access; gateways, capacity, operating costs, and applicable provider/regulatory terms remain necessary.

This scope describes the intended direction, not implemented functionality. The current repository contains requirements, architecture, schemas, and planning documentation; it does not yet contain a working application or network.

### Platform principles

- Windows-hosted initially so people can install it without replacing their operating system.
- Manually started only; no automatic startup, scheduled tasks, unattended services, or silent background launch.
- Deny-by-default, granular, visible, auditable, and revocable permissions for files, drives, software execution, hardware, network, compute, storage, and gateway sharing.
- Members retain control of their own computers, data, and contributions; founder stewardship does not create hidden access to member devices.
- AI may propose and prepare maintenance or self-improvement changes, but high-impact actions require appropriate owner approval, tests, and rollback capability.
- Local communications and services should remain useful when upstream internet is unavailable.
- Clearly distinguish planned, prototyped, implemented, tested, and verified capabilities.
