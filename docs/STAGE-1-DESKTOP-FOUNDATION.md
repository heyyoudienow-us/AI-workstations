# Stage 1 — Desktop foundation

## Goal
Create the first runnable Windows desktop shell before connecting AI providers, GitHub synchronization, hardware control, or autonomous agents.

## Stage 1 scope
- Python standard-library Tkinter UI to avoid an initial third-party dependency.
- Manual launch only; no installer, service, scheduled task, startup entry, or background auto-launch.
- Visible Start, Pause, Resume, and Stop controls.
- Local SQLite persistence for task records and session state.
- Basic task creation and status display.
- Clear disclosure that agent/provider execution is not connected yet.
- Local data stored under the user's application-data directory, not in the repository.

## Safety boundaries
- No network access, GitHub writes from the app, shell execution, file-system browsing, drive access, hardware control, or provider credentials in this milestone.
- No task runs automatically. Adding a task records it; it does not execute it.
- Pause and Stop are local lifecycle controls only; no hidden worker process exists.
- No startup registration or unattended service.

## Acceptance criteria
1. App opens only when manually launched.
2. Dashboard displays lifecycle state and saved tasks.
3. User can add a task and see it persist after closing/reopening.
4. Start/Pause/Resume/Stop transitions are visible and validated.
5. No AI agent or provider is represented as connected or running.
6. Tests cover persistence and lifecycle transitions.
7. Documentation clearly separates implemented behavior from planned capabilities.

## Next stages
- Stage 2: permission model and auditable permission prompts.
- Stage 3: GitHub shared-memory adapter with conflict-safe reads/writes.
- Stage 4: provider registry and adapters.
- Stage 5: Command AI planner, bounded scheduler, worker/verifier/fixer orchestration.

This stage is a safe foundation, not the finished AI Workstation.