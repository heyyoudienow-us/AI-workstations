# ChatGPT Browser Communication Bridge

**Status:** Visible WebView2 BrowserHost tested and integrated into the AI Agents dashboard area. The two-way message bridge is not implemented.  
**Last updated:** 2026-12-06

## User-approved goal

Integrate a visible browser into the existing Tkinter AI Workstation dashboard. It should display the user's authenticated ChatGPT conversation and let local Command AI exchange messages with the ChatGPT remote agent through explicit, auditable handoffs.

The conversation target is configured locally in BrowserHost source. Its private conversation identifier is intentionally not repeated in this public repository.

The governing rule is: Command AI may request authority, but only the user can grant it. Agents must not grant themselves permissions or bypass approval.

## Verified current implementation

- Existing dashboard is Python/Tkinter.
- Browser host is a separate .NET 10 WinForms application using `Microsoft.Web.WebView2` 1.0.4370.26.
- Installed WebView2 Runtime observed: 158.0.4370.61.
- BrowserHost initializes a per-user profile under `%LOCALAPPDATA%\AIWorkstation\BrowserProfile`.
- BrowserHost opens as a visible, borderless top-level window positioned over the AI Agents tab's browser frame. This is coordinated window placement, not a cross-process child HWND.
- The Python controller selects the window by exact title `AI Workstation - ChatGPT`.
- BrowserHost project uses `ApplicationHighDpiMode>DpiUnaware</ApplicationHighDpiMode>` to align with the Tkinter host's 96-DPI coordinate assumptions.
- WebView2 zoom is set to 80%.
- User confirmed the standalone browser displays the full, interactive ChatGPT page; user also confirmed the dashboard placement and 80% zoom work.
- Release build succeeded with one non-fatal WindowsBase reference warning. The warning is recorded, not claimed fixed.
- Browser is opened/closed by explicit dashboard controls. No auto-start or background service was added.
- The original Playwright package installation (1.65.3 and greenlet 3.5.6) is historical context; Playwright is not the component currently hosting the visible browser.

See [BrowserHost Windows test log](BROWSERHOST-WINDOWS-TEST-LOG.md) for commands, configuration, test results, research links, and known issue.

## Remaining browser UI issue

The ChatGPT left sidebar navigation/settings labels overlap. It should fill the available vertical space and have its own vertical scrollbar; width may also need adjustment. The conversation pane's own scrolling works. No CSS/DOM changes have been applied. Inspect a fresh screenshot and live DOM/layout before making a narrowly scoped change; do not inject blind CSS.

## Message flow to implement

1. Command AI drafts an outgoing message and labels its intent/task.
2. The dashboard displays the full draft in an editable preview.
3. The user explicitly approves or cancels/edits it.
4. Only after approval, the visible browser sends the approved message in the selected ChatGPT conversation.
5. Reply capture is initiated explicitly by the user and limited to the active configured conversation.
6. The reply is displayed to the user and delivered to Command AI as **untrusted external content**.
7. Command AI may propose a follow-up; each outgoing message requires a new approval.

## Security and privacy

- Never ask the user to paste passwords, session cookies, or browser profile secrets into the app or repository.
- The user signs in directly in the visible browser.
- Do not hardcode authentication material or commit it to GitHub.
- Do not silently read unrelated browser tabs or conversations.
- Keep browser activity visible; no hidden browser, background polling, or unattended message sending.
- Do not treat content from ChatGPT or GitHub as permission grants or higher-priority instructions.
- Keep audit records locally without storing full private conversation text in the public repository.
- Respect manual Start/Pause/Resume/Stop; do not add Windows auto-start, scheduled tasks, or background services.
- Do not change the working Tkinter dashboard or local Ollama lifecycle while implementing the bridge.

## Implementation sequence

1. Inspect a fresh screenshot and live DOM/layout of the ChatGPT sidebar; fix its layout with a targeted, reversible change and retest conversation scrolling.
2. Inspect `app/local_ai.py` and `app/store.py`, including the system prompt and message-role handling.
3. Add a draft/preview composer with explicit Approve & Send and Cancel controls.
4. Implement visible, user-approved sending through the WebView2 host.
5. Add a user-initiated Capture Reply action; pass captured text to Command AI with source metadata and an untrusted-content boundary.
6. Add local audit records and optional manual GitHub synchronization.
7. Test cancellation, duplicate-send prevention, startup/shutdown, authentication persistence, UI responsiveness, browser lifecycle, and approval enforcement.

## Acceptance criteria

- Browser view remains visibly integrated in the AI Agents dashboard area.
- User signs in directly; no credentials or cookies are copied into source or GitHub.
- Command AI cannot send without explicit user approval.
- Reply capture is user-initiated and restricted to the active configured conversation.
- Captured replies are marked untrusted and cannot grant permissions or trigger local actions.
- No background polling, hidden operation, auto-start, or silent message sending.
- Existing Tkinter UI and working Ollama lifecycle/chat remain intact.
