# Desktop Interface and SDR Expansion

**Status:** Approved requirements / design specification. Not implemented.
**Date:** 2026-12-06

## User-approved direction

Build the AI Workstation as a Python-based Windows desktop application with a graphical interface. The user wants:
- A main dashboard with clear status and progress.
- Visible Start, Pause, Resume, and Stop controls. Start and Resume are always manual actions.
- A preview/workspace window for viewing relevant output, previews, logs, or artifacts.
- Tabs that show what work is being done, which agents are working, task status, verification, and blockers.
- A modular architecture that can support software-defined radio (SDR) hardware and future SDR-based applications.

## Proposed desktop technology

Use Python for the application and orchestration logic. Evaluate a native-feeling Python desktop UI framework (initial candidate: PySide6 / Qt) before implementation. Do not treat the framework choice as final until a small UI prototype is reviewed.

Keep the UI separate from core services so the orchestration engine can be tested without the window and the UI can be changed without rewriting agent logic.

## Proposed interface layout

- **Dashboard:** overall system state, active jobs, progress, resource usage, provider/agent health, and recent events.
- **Tasks:** parent jobs and task dependency view; status, owner, priority, deadlines, and next action.
- **Agents:** available agents, roles (manager/worker/verifier/fixer), capabilities, provider limits, health, and current assignment.
- **Workspace / Preview:** selected task's live output, previewable artifacts, logs, diffs, and review findings. Preview content is isolated; it does not execute automatically.
- **Memory / GitHub:** shared-memory sync status, recent project events, and links to canonical records.
- **SDR:** future module for compatible SDR devices, device status, frequency/spectrum displays, and application-specific workflows when supported hardware and requirements are selected.
- **Settings / Permissions:** explicit per-resource permissions and provider settings. Deny by default.

Tabs should allow the user to inspect concurrent work without losing the main dashboard. The UI should distinguish queued, running, blocked, completed, and independently verified work.

## SDR extensibility

Treat SDR as a future hardware/application capability, not a requirement to buy or connect hardware now. Create a provider-neutral device adapter boundary so future SDR support does not become entangled with the AI agent scheduler.

Before selecting a radio library or device integration, identify the intended SDR hardware and supported operating systems/interfaces. Candidate integrations may include SoapySDR or GNU Radio where appropriate, subject to hardware compatibility and licensing review.

Potential future SDR module boundaries:
- Device discovery and explicit user-authorized connection.
- Device capability registry (frequency range, bandwidth, sample formats/rates, gain controls, transmit/receive support).
- Receive/transmit permission separation; transmit disabled by default and requires explicit user approval.
- Spectrum/waterfall and signal preview components.
- Recording/playback and analysis workflows with clear storage permissions.
- Device-specific adapters isolated from the main application.
- Safety, legal, and radio-regulatory constraints enforced before any transmission capability is enabled.

Do not assume all SDR devices support transmission, do not transmit automatically, and do not implement signal interception or decoding workflows until the intended lawful use case and device are defined.

## Safety and lifecycle requirements

- Manual launch only; no Windows auto-start, scheduled tasks, unattended background service, or silent launch.
- Visible Start, Pause, Resume, and Stop controls.
- Pause stops new dispatch and safely checkpoints active tasks; Resume requires a user click.
- Stop prevents further work until manually restarted.
- File, drive, network, software execution, CPU/GPU, and SDR device permissions are explicit, scoped, visible, and revocable.
- SDR receive and transmit permissions are separate; transmit is deny-by-default.
- Previewing an artifact must not execute it.
- High-impact, destructive, external, or hardware-changing actions require approval.
- Keep secrets and sensitive personal data out of the public GitHub repository.

## Proposed implementation sequence

1. Prototype the Python desktop shell and dashboard; compare PySide6 with alternatives before finalizing.
2. Add the manual lifecycle controller and permission UI before autonomous agent execution.
3. Add task/agent tabs and a read-only preview workspace.
4. Connect persistent state, checkpoints, and GitHub shared memory.
5. Connect the Command AI scheduler and worker/verifier/fixer status feeds.
6. Add provider and resource monitoring.
7. Add an isolated SDR extension interface and a placeholder SDR tab.
8. Implement a specific SDR adapter only after the user chooses hardware and a lawful application.

## Not yet implemented

No desktop UI, preview window, tabs, SDR device adapter, SDR library, hardware connection, or radio functionality has been built or tested. This document records approved direction and proposed architecture only.
