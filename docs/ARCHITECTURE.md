# Architecture and Build Plan

## High-level flow

```text
User
  |
Desktop UI (manual launch; Pause / Resume / Stop)
  |
Permission & Policy Gate
  |
Central Task Orchestrator ---- Persistent State / Checkpoints / Audit Log
  |
Agent Selection & Provider Registry
  |                         |
Cloud Provider Adapters     Local Agent Adapters
  |
Quota + File Transfer Preflight
  |
Approved execution and result verification
  |
Task result / progress update to user
```

The permission gate applies before any operation that accesses resources or causes external/system effects. The quota/transfer preflight applies before provider file or data transfers.

## Lifecycle state machine

Expected states:
- **Stopped:** no work running; app is not active.
- **Idle:** app manually opened, no active task.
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
- Stable task ID and user goal.
- Steps/dependencies and assigned agent/provider/model.
- Required capabilities and permission scopes.
- Inputs and references to files (not secret contents).
- Status, timestamps, retries, errors, and outputs.
- Checkpoint/recovery data and next action.
- Verification result and user approvals.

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
- Run a named application or approved command.
- Use CPU/GPU within a defined resource ceiling.
- Use network for a named provider/action.
- Install/update software.
- Change Windows settings.

A broad permission should not be inferred from a narrow one. Permission grants must not silently persist beyond their intended scope.

## Local resource policy

Use the user's recorded PC profile as a planning baseline, not as proof that resources are currently available. Detect current load and thermal/power constraints before scheduling. Never run stress tests, change clocks/power settings, or write to drives without explicit permission.

## Reliability and security tests

- Confirm clean install and manual launch.
- Confirm no startup entry, scheduled task, or service is created.
- Confirm Pause prevents new dispatch and safely checkpoints.
- Confirm Resume only follows user action.
- Confirm Stop prevents further actions.
- Confirm denied permissions block access.
- Confirm permission revocation takes effect.
- Simulate provider outage, timeout, quota exhaustion, and rate limiting.
- Test file type/size boundaries and transfer integrity.
- Test crash/restart recovery without automatic app launch.
- Scan repository and logs for secrets.

## Build order

Implement safety/lifecycle and persistence before enabling autonomous provider execution. Add provider integrations incrementally and test each one against its published limits.
