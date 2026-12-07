

## 2026-12-06 — BrowserHost named-pipe PING verified

- Added a restricted .NET named-pipe server in the local BrowserHost using pipe name `AIWorkstation.BrowserHost` and `PipeOptions.Asynchronous | PipeOptions.CurrentUserOnly`.
- Diagnosed an access-denied connection caused by a stale elevated BrowserHost process (PID 1836) while the current Python app and new BrowserHost were non-elevated. BrowserHost's embedded manifest was inspected and explicitly declares `requestedExecutionLevel level="asInvoker"`; it does not itself request elevation.
- Restarted Windows to clear the stale elevated process. Relaunched the dashboard normally; verified one Python process (PID 3652) with BrowserHost child (PID 19052), no stale duplicate.
- PowerShell named-pipe client successfully sent `{"type":"PING"}` and received `{"ok":true,"type":"PONG","service":"BrowserHost"}`.
- This verifies Python-compatible local process ↔ BrowserHost named-pipe transport at the protocol smoke-test level. It does **not** yet verify WebView2 page messaging, ChatGPT message sending/capture, or an AI-to-AI exchange.
- Next: add a narrowly scoped WebView2 host message interface with origin validation and explicit user-triggered actions; keep the browser visible and treat all page content as untrusted. Preserve CurrentUserOnly and run both processes at the same normal privilege level.
