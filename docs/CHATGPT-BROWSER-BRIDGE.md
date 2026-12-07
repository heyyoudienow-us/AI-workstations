

## 2026-12-06 — Named-pipe transport milestone

- BrowserHost now has a local named-pipe endpoint named `AIWorkstation.BrowserHost`, configured with `PipeOptions.Asynchronous | PipeOptions.CurrentUserOnly`.
- A normal, non-elevated PowerShell client successfully sent a JSON-line PING and received `{"ok":true,"type":"PONG","service":"BrowserHost"}` after a Windows restart cleared a stale elevated BrowserHost process.
- The BrowserHost executable manifest was inspected and uses `asInvoker`; the old process's elevated token came from its launch context, not an explicit administrator request in the executable manifest.
- This milestone proves only local client ↔ BrowserHost named-pipe request/response. It does not yet prove page-to-host WebView2 messaging, ChatGPT sending/capture, or AI-to-AI exchange.
- Preserve `CurrentUserOnly`; keep the Python app and BrowserHost at the same normal privilege level.
