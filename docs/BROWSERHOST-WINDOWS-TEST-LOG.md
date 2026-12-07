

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

## 2026-12-06 — Dashboard handshake retry test (verified)

### Test sequence

- BrowserHost process was confirmed running from the expected Release executable.
- Windows named-pipe open test succeeded for the AIWorkstation.BrowserHost pipe.
- Independent Python/ctypes protocol test sent 16 bytes containing a JSON PING line and received:
  ```json
  {"ok":true,"type":"PONG","service":"BrowserHost"}
  ```
- The dashboard's initial one-shot PING was identified as timing-sensitive: it ran after the top-level window was found, but before WebView2 initialization necessarily finished starting the pipe server.
- Local Python dashboard code was changed to retry PING every 250 ms for up to 10 seconds. A backup was created before editing, and python -m py_compile completed without errors.
- After restarting the dashboard, the user confirmed the UI displayed the connected / PING-PONG verified status.

### Result and limits

- Verified: the dashboard's Python process can complete the BrowserHost named-pipe PING/PONG handshake when startup timing is handled with retries.
- Not verified: WebView2 page-to-host messaging, ChatGPT message delivery, reply capture, Command AI integration, or autonomous AI exchange.
- Keep the current-user-only pipe restriction and same-user privilege model. Do not add background polling or automatic message sending.
- The Python source change remains local and has not been committed to this repository; this entry records the observed test result only.
## 2026-12-06 — Manual ChatGPT sign-in confirmed

- User confirmed they successfully signed into ChatGPT in the visible BrowserHost window.
- This confirms the embedded browser can display ChatGPT and accept a user-managed sign-in.
- No credentials, cookies, tokens, browser-profile contents, or private conversation URL are recorded.
- This does not verify automated message composition, sending, DOM/page capture, reply forwarding, or Command AI integration.