# AI Workstation — Project State

**Updated:** 2026-12-06  
**Repository:** heyyoudienow-us/AI-workstations  
**Default branch:** main  
**Status:** Requirements, architecture, shared memory, and multi-agent orchestration design documented. Application implementation is not yet present in this repository.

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
- **Shared agent memory:** GitHub is the durable common project memory. Agents read current state, assigned task, relevant decisions, and recent events before working; they write structured progress, results, blockers, verification evidence, and next actions afterward.
- **Command AI delegation:** the local Command AI plans jobs, breaks them into dependency-linked tasks, assigns tasks to eligible agents, runs independent work in parallel when safe, sequences dependent work, and coordinates results.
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
- GitHub is the durable shared source of truth for project/task memory.
- Agents identify themselves and read the shared index, project state, task record, relevant decisions, and recent events before starting.
- Agents write concise structured updates at task claim, milestones, blockers, file changes, completion, and verification.
- Task records include owner, status, scope, dependencies, permissions, outputs, evidence, blockers, and exact next action.
- Preserve append-only event history; maintain a compact current-state snapshot.
- Use task leases, unique event IDs, branch/SHA checks, and conflict reconciliation to prevent overwrites.
- Every agent needs separately authorized least-privilege GitHub access; the Workstation remains the policy/permission authority.
- Public repository data must not include secrets, private conversation history, sensitive personal information, or private files.
- Full design and protocols: docs/SHARED-AGENT-MEMORY.md.

### Command AI multi-agent orchestration
- Local Command AI is the manager and dispatcher.
- Decompose parent jobs into a directed acyclic graph of tasks with dependencies and acceptance criteria.
- Assign independent tasks in parallel; wait for upstream outputs before dependent tasks.
- Support worker/builder, independent verifier/reviewer, and fixer/corrector roles.
- Re-review corrected outputs; record evidence and separate completion from verification.
- Adapt team size from one agent to all eligible agents based on job size, independence, capability, quota, cost, risk, deadline, and hardware limits.
- Bound concurrency, retries, time, and cost; allow user-defined limits and approval requirements.
- Keep clear file ownership and interface contracts to prevent conflicting edits.
- Track assignments, agent health, task dependencies, progress, blockers, and aggregate job status.
- Detailed design: docs/SHARED-AGENT-MEMORY.md and docs/ARCHITECTURE.md.

### Provider limits and file handling
Maintain provider/model-specific records for:
- Context window and input/output token limits.
- Supported modalities and file formats.
- Maximum upload/download file sizes.
- Per-request and per-project storage constraints.
- Rate limits and transfer limits.
- Published daily/monthly quotas and usage, when measurable.

Before transfer:
1. Identify destination provider/model and intended operation.
2. Check file type, size, and applicable provider restrictions.
3. Check request/project capacity and remaining quota where known.
4. If blocked, propose an eligible alternative or approved safe chunking/compression.
5. Preserve original files and verify transfer integrity.
6. Log outcome without recording secrets.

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
- Persistent project and task records.
- Checkpoint and recovery support.
- Track current step, completed work, pending work, blockers, outputs, and next action.
- Do not discard or overwrite working drafts/configurations without approval.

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
- Initial operational shared-memory records exist in memory/.
- No GitHub adapter, automated agent read/write workflow, Command AI dispatcher, task scheduler, agent authentication/leases, or synchronization UI has been implemented yet.
- No application source code or executable has been committed in this repository yet.
- No claim is made that any subsystem is implemented or tested.
- Documentation changes do not install software or change the user's Windows configuration.
- No new agent access or permissions were granted by these documentation changes.

## Next build milestones

1. Select application language and desktop framework.
2. Define lifecycle state machine and permission schema.
3. Define machine-readable job, task DAG, agent, event, and verification schemas.
4. Implement persistent task/checkpoint store and GitHub shared-memory adapter.
5. Implement local Command AI planner, dispatcher, and bounded scheduler.
6. Add worker, verifier, and fixer roles with independent review/re-verification.
7. Add provider registry and adapters incrementally.
8. Implement transfer preflight, quotas, fallback, and integrity verification.
9. Add local resource controls, audit UI, and tests.
10. Package and verify that installation/updates never create auto-start behavior.
