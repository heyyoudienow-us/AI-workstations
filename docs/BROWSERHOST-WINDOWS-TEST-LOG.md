

## 2026-12-06 — Named-pipe transport smoke test (verified)

### Implementation tested

- BrowserHost contains a named-pipe server using the name `AIWorkstation.BrowserHost`.
- Server uses `PipeOptions.Asynchronous | PipeOptions.CurrentUserOnly`; this restriction was retained.
- A JSON-line `PING` request receives a JSON-line `PONG` response.

### Diagnosis and test evidence

- An earlier connection attempt returned Access Denied. Process-token inspection showed an old BrowserHost process (PID 1836) was elevated while the new BrowserHost (PID 19584) and Python app (PID 19244) were not elevated.
- The extracted BrowserHost executable manifest declared `requestedExecutionLevel level="asInvoker"`, so the executable did not itself request elevation; it inherits its launcher's token.
- The stale elevated process could not be stopped from a normal PowerShell session. A normal Windows restart cleared it.
- After restart, process inspection showed one Python app (PID 3652) and one BrowserHost child (PID 19052), with no stale duplicate.
- A PowerShell named-pipe client successfully sent `{"type":"PING"}` and received:
  ```json
  {"ok":true,"type":"PONG","service":"BrowserHost"}
  ```

### What this proves — and does not prove

- **Verified:** the named pipe is discoverable, a same-user/non-elevated client can connect, BrowserHost receives the PING request, and it returns the expected PONG response.
- **Not yet verified:** WebView2 JavaScript/native messaging, ChatGPT page DOM interaction, outgoing message delivery, reply capture, local Command AI handoff, or any completed AI-to-AI conversation.
- Keep the Python dashboard and BrowserHost at the same normal privilege level. Do not run the whole app as administrator and do not remove `CurrentUserOnly` to work around access errors.

### Next step

Implement and test the WebView2 page-to-host message path separately, with strict origin validation, explicit user-triggered send/capture actions, and untrusted-content handling. Do not introduce hidden browsing, background polling, automatic sending, credential/cookie extraction, or unrelated conversation scraping.
