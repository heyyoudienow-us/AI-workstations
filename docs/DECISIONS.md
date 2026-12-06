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
