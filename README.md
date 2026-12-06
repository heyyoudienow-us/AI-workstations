# AI Workstations

**Project:** A user-controlled AI manager/workstation that coordinates multiple AI providers and local agents from one application.

This repository is the source of truth for the project's requirements, architecture, workstation profile, implementation plan, decisions, and build history.

## Non-negotiable operating rules

- **Manual start only:** never auto-start with Windows, create scheduled tasks, install an unattended service, or silently launch in the background.
- **User control:** visible Pause, Resume, and Stop controls. Resume requires an explicit user action.
- **Permissions off by default:** no drive, file, software, hardware, network, installation, or system-setting access without an explicit permission appropriate to that action.
- **No silent consequential actions:** explain and obtain approval before destructive changes, external uploads, installs, or system modifications.
- **Continuity:** preserve project context, task progress, drafts, artifacts, decisions, and verified checkpoints. Resume rather than repeat completed work.
- **Verified reporting:** distinguish planned, attempted, tested, and verified work. Never claim success without checking.
- **Protect secrets:** never commit API keys, passwords, tokens, or private credentials.

## Workstation baseline

Last user-provided/verified profile (December 2026; recheck before hardware-sensitive work):

| Component | Details |
|---|---|
| OS | Windows 11, build 26300.10075 |
| CPU | Intel Core i9-9900K, 8 cores / 16 threads, 3.6 GHz base, up to 5.0 GHz |
| GPU | NVIDIA GeForce RTX 3060, 12 GB VRAM |
| RAM | 31.9 GB installed; 2×16 GB Corsair CMW32GX4M2C3200C16 @ 3200 MT/s verified |
| Motherboard | ASUS PRIME Z390-A |
| Display | 67-inch 4K, 120 Hz TV |

Possible extra 2×8 GB memory modules are unconfirmed and must not be assumed functional.

## Product vision

One central application manages multiple AI systems—cloud providers and local models—so tasks can be assigned to the most suitable available agent. It tracks what each agent can do, what it costs or permits, its limits, and the progress of every task. It should use the local PC intelligently without taking control away from the user.

## Planned system architecture

1. **Desktop application and lifecycle**
   - Windows desktop interface, manually launched.
   - Clear idle/running/paused/stopping/stopped states.
   - Pause prevents new work and reaches a safe checkpoint; Resume is deliberate; Stop prevents further actions.
   - No auto-start or background service.

2. **Central orchestrator**
   - Accepts a user task, breaks it into steps, selects eligible agents, routes work, handles dependencies, retries, and handoffs.
   - Tracks task ownership, inputs, outputs, deadlines, status, and checkpoints.
   - Requires user approval for actions outside granted permissions.

3. **Provider and model registry**
   - Provider adapters for cloud AI services and local models.
   - Records model identity, capabilities, context/token limits, supported input/output modalities, tool support, availability, and known constraints.
   - Treats provider limits as changeable data; refreshes or verifies them rather than assuming they are permanent.

4. **Quota, file-transfer, and capacity manager**
   - Tracks documented upload/download limits, accepted file types, maximum file sizes, per-request and per-project storage limits, transfer/rate limits, and published daily/monthly quotas.
   - Performs preflight checks before sending or downloading a file.
   - Estimates remaining capacity only when reliable information is available.
   - If a provider cannot accept a task/file, selects another eligible agent or uses approved chunking/compression only if meaning and file integrity can be preserved.
   - Verifies checksums or equivalent integrity evidence after transfers.

5. **Permission and safety manager**
   - Deny-by-default permissions scoped by resource, action, and duration where practical.
   - Separate permissions for drives/files, software execution, CPU, GPU, memory, network, and system changes.
   - Shows what is being accessed and why; supports revocation.
   - Sensitive or destructive operations require a clear confirmation step.

6. **Local resource manager**
   - Monitors CPU, GPU, RAM, storage, temperature/load where available, and network use.
   - Schedules local work within user-approved limits.
   - Does not assume permission to read/write drives or control devices simply because they are detected.

7. **State, memory, and checkpoint store**
   - Persists user-approved project context, task state, decisions, drafts, artifacts, and recovery checkpoints.
   - Records enough information to resume after application closure or a failed provider call.
   - Separates secrets from ordinary project data.

8. **Audit and progress log**
   - Records task events, approvals, provider/model used, transfers, retries, results, errors, and verification.
   - Never writes credentials or secrets to logs.
   - Makes the current state and recent actions visible to the user.

## Build sequence

- **Stage 0 — Requirements and safety:** document requirements, hardware baseline, permission model, and lifecycle rules.
- **Stage 1 — Application foundation:** create a manually launched desktop shell, configuration, visible lifecycle states, and safe shutdown.
- **Stage 2 — Permission controls:** implement deny-by-default resource permissions and audit events before enabling powerful actions.
- **Stage 3 — Persistence:** add project/task database, checkpoints, recovery, and progress display.
- **Stage 4 — Provider registry:** add provider adapter interface and model capability/limit records.
- **Stage 5 — Orchestration:** add task queue, routing, dependencies, retries, and handoffs.
- **Stage 6 — Transfer preflight:** implement file validation, quota/capacity checks, fallback strategy, and integrity verification.
- **Stage 7 — Local resource scheduling:** add user-approved CPU/GPU/RAM/storage/network controls and monitoring.
- **Stage 8 — Testing and packaging:** test pause/resume/stop, crash recovery, permission denial/revocation, transfer edge cases, and confirm installer does not add auto-start behavior.

Stages are planned, not claimed as completed. Do not skip safety and persistence foundations to add autonomous execution early.

## Current status

The repository is being used to preserve the project definition and build history. **A working AI Workstation application has not yet been committed here.** No local PC settings, startup entries, scheduled tasks, services, or installed software were changed by writing this documentation.

## Documentation

- [Project state](docs/PROJECT-STATE.md)
- [Architecture and build plan](docs/ARCHITECTURE.md)
- [Design decisions](docs/DECISIONS.md)
- [Build progress log](docs/PROGRESS.md)
