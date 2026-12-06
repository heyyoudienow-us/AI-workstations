# AI Workstations

**Project:** A user-controlled AI manager/workstation that coordinates multiple AI providers and local agents from one application.

This repository is the source of truth for the project's requirements, architecture, shared agent memory, workstation profile, implementation plan, decisions, and build history.

## Non-negotiable operating rules

- **Manual start only:** never auto-start with Windows, create scheduled tasks, install an unattended service, or silently launch in the background.
- **User control:** visible Pause, Resume, and Stop controls. Resume requires an explicit user action.
- **Permissions off by default:** no drive, file, software, hardware, network, installation, or system-setting access without an explicit permission appropriate to that action.
- **No silent consequential actions:** explain and obtain approval before destructive changes, external uploads, installs, or system modifications.
- **Continuity:** preserve project context, task progress, drafts, artifacts, decisions, and verified checkpoints. Resume rather than repeat completed work.
- **Shared agent memory:** GitHub is the durable shared project memory. Every authorized agent reads the current project/task state before work and writes concise structured progress, evidence, blockers, and next actions afterward. The Workstation coordinates agents and enforces permissions.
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

## Shared agent memory

GitHub serves as the common memory between agents, not merely as a place to store documentation. Agents must read the shared project state, assigned task, relevant decisions, and recent events before starting. They then record task claims, milestones, results, blockers, verification evidence, and the exact next action. Structured records and append-only events make handoffs short and reliable.

The Workstation remains the coordinator and permission authority. Each agent requires separately authorized least-privilege repository access. Task leases, commit/branch checks, and conflict reconciliation prevent agents from overwriting one another. Because this repository is public, it must never contain secrets, private conversations, sensitive personal information, or private files.

See [Shared Agent Memory Design](docs/SHARED-AGENT-MEMORY.md).

## Planned system architecture

1. **Desktop application and lifecycle** — manually launched Windows desktop interface with clear idle/running/paused/stopping/stopped states.
2. **Central orchestrator** — decomposes tasks, selects agents, routes work, handles dependencies, retries, and handoffs.
3. **Shared memory adapter** — reads/writes GitHub project, task, decision, event, and artifact records with sync and conflict handling.
4. **Provider and model registry** — records model identity, capabilities, context/token limits, supported modalities, tools, availability, and known constraints.
5. **Quota, file-transfer, and capacity manager** — validates provider limits and transfer integrity before data movement.
6. **Permission and safety manager** — deny-by-default, scoped, visible, and revocable access controls.
7. **Local resource manager** — monitors and schedules local work only within user-approved limits.
8. **State, checkpoint, and audit store** — persists progress and records verifiable actions without secrets.

## Build sequence

- **Stage 0 — Requirements and safety:** document requirements, hardware baseline, permission model, and lifecycle rules.
- **Stage 1 — Application foundation:** create a manually launched desktop shell, configuration, visible lifecycle states, and safe shutdown.
- **Stage 2 — Permission controls:** implement deny-by-default resource permissions and audit events before enabling powerful actions.
- **Stage 3 — Persistence and shared memory:** add task database/checkpoints, GitHub memory schemas and adapter, agent read/write protocol, synchronization, and conflict handling.
- **Stage 4 — Provider registry:** add provider adapter interface and model capability/limit records.
- **Stage 5 — Orchestration:** add task queue, routing, dependencies, retries, and handoffs.
- **Stage 6 — Transfer preflight:** implement file validation, quota/capacity checks, fallback strategy, and integrity verification.
- **Stage 7 — Local resource scheduling:** add user-approved CPU/GPU/RAM/storage/network controls and monitoring.
- **Stage 8 — Testing and packaging:** test pause/resume/stop, crash recovery, permission denial/revocation, concurrent agent writes, transfer edge cases, and confirm installer does not add auto-start behavior.

Stages are planned, not claimed as completed. Do not skip safety and persistence foundations to add autonomous execution early.

## Current status

Requirements and architecture are documented. The dashboard chat now uses a first local-only Ollama adapter by default (`qwen3:8b` target); it contacts only the loopback API and has no cloud fallback. The existing OpenAI adapter remains in the source but is not called by the dashboard. The local runtime and model have not yet been installed/downloaded, and tests and Windows inference are still unverified. Agent execution, GitHub synchronization from inside the app, and hardware control are not connected. No new agent access has been granted. No Windows startup settings, scheduled tasks, services, or background launchers have been changed.

## Documentation

- [Project state](docs/PROJECT-STATE.md)
- [Architecture and build plan](docs/ARCHITECTURE.md)
- [Shared agent memory design](docs/SHARED-AGENT-MEMORY.md)
- [Design decisions](docs/DECISIONS.md)
- [Build progress log](docs/PROGRESS.md)
- [BrowserHost Windows test log](docs/BROWSERHOST-WINDOWS-TEST-LOG.md)
- [ChatGPT browser bridge status](docs/CHATGPT-BROWSER-BRIDGE.md)


## Expanded long-term vision: an AI-powered computing and communications ecosystem

The project is broader than an AI desktop assistant or coding tool. The long-term product is an **AI-powered, self-developing computing and communications ecosystem**: a Windows-hosted platform where coordinated AI agents can create and maintain software, operate user-authorized hardware, coordinate distributed computing and storage, build communications services, and help develop a community-powered independent backup network.

Its intended capability areas are:

- **Software engineering environment:** create, edit, build, compile, test, package, deploy, and maintain software on explicitly approved local drives and workspaces.
- **Coordinated AI teams:** delegate research, implementation, review, correction, and verification to specialized agents, with evidence-based completion.
- **Computer and hardware operations:** monitor and manage approved local resources and connected devices through scoped, audited interfaces.
- **Distributed community computing:** connect participating nodes for opt-in compute, storage, services, and information sharing.
- **Communications infrastructure:** integrate future SDR, wireless, mesh, and store-and-forward technologies where technically and legally appropriate.
- **Resilient internet access:** connect community networks through independently operated upstream gateways when available, while retaining local communications and services during upstream outages.

This is a long-term vision, not a claim that these capabilities already exist. Implementation must proceed in safe, testable stages. The application remains manually launched, permission-controlled, transparent, and revocable. It must not gain silent access to member devices or run unattended in the background.

The platform is intended to be founder-led in project stewardship while preserving participating members' control over their own computers, data, devices, and contributions. Community governance and technical mechanisms will be designed as the network matures.


## First runnable desktop foundation (Stage 1)

The initial Python/Tkinter application source is in `app/`. It provides a manually launched dashboard, visible Start/Pause/Resume/Stop state, task entry, and local SQLite persistence. Run `run.bat` on Windows or use `python -m app.main` from the repository root. Python 3 with Tk support is required; no third-party Python packages are needed.

This is a desktop-shell prototype only. Tasks are recorded but not executed. No AI agents, provider APIs, GitHub app sync, drive access, shell execution, network operations, or hardware controls are enabled. Closing the app records Stopped so reopening never resumes work automatically. See [Stage 1 scope and acceptance criteria](docs/STAGE-1-DESKTOP-FOUNDATION.md).
