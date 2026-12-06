# Provider Registry

Create one record per AI provider/model integration.

Track, where published and verified:
- Provider and model identity/version.
- Supported capabilities, modalities, tools, and file types.
- Context and input/output token limits.
- Maximum upload/download sizes.
- Per-request and per-project storage limits.
- Rate/transfer limits and concurrency rules.
- Daily/monthly quotas and usage visibility.
- Source URL and last-verified timestamp.
- Known unknowns and adapter-specific errors.

Never guess limits. Unknown values must remain explicitly unknown. Recheck changing provider limits before relying on them. Never store credentials in provider records.

**Current status:** No provider adapters have been implemented in this project.
