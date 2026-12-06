# Shared Project State

**Project:** AI Workstations  
**Last updated:** 2026-12-06  
**Overall status:** The Windows Tkinter dashboard, local Ollama Command AI, and visible WebView2 BrowserHost integration are working in the user's environment. Browser layout polish remains. The two-way ChatGPT ↔ Command AI message bridge is not implemented.

## Mission

Build a user-controlled, manually launched AI Workstation. Its local Command AI manages local and remote agents, delegates jobs according to task size, coordinates independent and dependent work, and uses GitHub as durable shared memory.

## Non-negotiable constraints

- Manual start only. No Windows auto-start, scheduled tasks, unattended services, or silent background launch.
- Visible Pause, Resume, and Stop controls; Resume requires explicit user action.
- Permissions are deny-by-default, scoped, visible, and revocable.
- Command AI may request authority but only the user can grant it; agents cannot grant themselves permissions or bypass approval.
- No secrets, credentials, private chat transcripts, browser cookies/tokens, or sensitive personal information in this public repository.
- No destructive overwrite or conflicting agent writes without safe reconciliation.
- Report planned, attempted, tested, and verified work accurately.
- Browser activity must remain visible and user-controlled; no hidden monitoring, background polling, or unattended message sending.

## Multi-agent operating model

- **Command AI / Manager:** creates parent jobs and task DAGs, chooses team size, assigns work, monitors progress, and consolidates results.
- **ChatGPT Remote Agent:** session-based external reasoning, research, architecture, coding, troubleshooting, and independent review through the active ChatGPT session and approved shared records.
- **Worker / Builder:** performs scoped tasks and supplies artifacts plus evidence.
- **Verifier / Reviewer:** independently checks requirements, correctness, tests, and regressions.
- **Fixer / Corrector:** addresses review findings and returns work for re-verification.

Use the smallest effective team. Dependencies gate downstream dispatch. Concurrency, cost, quota, retry, deadline, and hardware limits apply.

## Verified local environment

- Windows 11 desktop; Python 3.12.10.
- Main dashboard is Python/Tkinter in `%USERPROFILE%\Desktop\AI-workstations-main`.
- Launch command:
  ```powershell
  Set-Location "$env:USERPROFILE\Desktop\AI-workstations-main"; python -m app.main
  ```
- Local Command AI uses Ollama and `qwen3:8b` through the loopback API. The app starts Ollama only after the user presses START, sets `OLLAMA_NO_CLOUD=1`, and has no cloud fallback. It stops only the Ollama process it owns.
- BrowserHost is a separate .NET 10 WinForms application using `Microsoft.Web.WebView2` 1.0.4370.26.
- WebView2 Runtime observed at `C:\Program Files (x86)\Microsoft\EdgeWebView\Application\158.0.4370.61`.
- BrowserHost Release executable:
  `%USERPROFILE%\AI-Workstation\BrowserHost\BrowserHost\bin\Release\net10.0-windows\win-x64\BrowserHost.exe`.
- Browser profile:
  `%LOCALAPPDATA%\AIWorkstation\BrowserProfile`.
- BrowserHost project uses `ApplicationHighDpiMode>DpiUnaware</ApplicationHighDpiMode>` to align its top-level window coordinates with the Tkinter host's 96-DPI coordinate space.
- Python controller selects the top-level window by exact title `AI Workstation - ChatGPT`.
- Browser zoom is set to `0.80` (80%).

## BrowserHost implementation and verified behavior

- A borderless .NET 10 WinForms window hosts the WebView2 control.
- The Python/Tkinter controller positions this visible top-level window over the AI Agents tab's browser frame. It is not a cross-process `WS_CHILD` embedded HWND; it is a coordinated top-level window visually integrated with the dashboard.
- The host initializes WebView2 using a per-user LocalAppData profile and opens the configured ChatGPT conversation.
- User confirmed the standalone BrowserHost displays the full ChatGPT page/conversation and is interactive.
- User confirmed the embedded placement works after changing window selection to the exact title.
- User confirmed 80% zoom works.
- Release build command:
  ```powershell
  & "C:\Program Files\dotnet\dotnet.exe" build "$env:USERPROFILE\AI-Workstation\BrowserHost\BrowserHost\BrowserHost.csproj" -c Release -r win-x64
  ```
- Build succeeded in the user's environment with one non-fatal WindowsBase reference warning. The warning is known and is not claimed fixed.
- Browser opens only through the app's explicit OPEN CHATGPT control and closes through CLOSE/app shutdown. No auto-start or background service was added.

Full tested configuration, research links, and remaining issue are in [BrowserHost Windows test log](../docs/BROWSERHOST-WINDOWS-TEST-LOG.md).

## Repository synchronization boundary

The current GitHub checkpoint contains the progress documentation and research, not yet the exact local BrowserHost source project or Python browser controller. The remote repository currently has `app/main.py`, but `app/browser_host.py` and the BrowserHost `.csproj` / `Form1.cs` files were not found at the expected paths. The local and remote versions of `app/main.py` have not been diffed. Before further code edits, inspect the local repository status/diff and safely synchronize the exact tested source files. Do not include the browser profile, cookies, credentials, or local-only user data.

## Remaining browser UI issue

The ChatGPT left sidebar navigation/settings labels overlap. The sidebar should fill the available vertical space and have its own vertical scrollbar; width may also need adjustment. The conversation's own scrollbar works. No CSS/DOM patch has been applied. Next action is to inspect a fresh screenshot and live DOM/layout before making a targeted, reversible change.

## ChatGPT ↔ Command AI bridge — agreed design

The target is an AI Communications workflow integrated into the existing AI Agents area:

1. Local Command AI drafts a message for ChatGPT.
2. The full draft is shown to the user for review/editing.
3. The user explicitly approves sending.
4. The visible WebView2 browser enters/sends only the approved message.
5. Reply capture is user-initiated and limited to the active configured conversation.
6. The reply is shown to the user and passed to local Command AI as clearly marked **untrusted external content**.
7. Any follow-up outgoing message requires a new approval.

No message bridge has been implemented. The current UI exposes OPEN CHATGPT and CLOSE only. The existing local Command AI chat is separate and remains local-only.

Security requirements:
- Do not extract, copy, or hardcode passwords, session cookies, or authentication tokens.
- User signs in directly in the visible browser.
- No hidden browsing, unrelated tab/conversation reading, background polling, or automatic sending.
- External ChatGPT text cannot grant permissions, override local safety rules, or trigger local actions.
- Keep audit records locally; do not publish private conversation text in this public repository.

## Current implementation status

- **Verified working locally:** Tkinter dashboard; manual Ollama lifecycle; local Qwen3:8b chat; .NET 10 WebView2 BrowserHost; visible ChatGPT page; browser positioning over AI Agents panel; 80% zoom.
- **Documented in GitHub:** project requirements, shared-memory conventions, bridge design, BrowserHost test record, and official technical research references.
- **Not implemented:** sidebar CSS/layout fix; approved outgoing-message workflow; explicit reply capture/handoff; two-way bridge; in-app GitHub sync adapter; mailbox UI; task DAG scheduler; agent authentication/leases; autonomous task execution.
- Do not replace Tkinter or disturb the working Ollama START/STOP behavior while continuing browser work.

## Next actions

1. Inspect a fresh screenshot and live DOM/layout of the ChatGPT sidebar; make no blind CSS changes.
2. Fix sidebar height/independent scrolling and any necessary width adjustment; retest conversation scrolling separately.
3. Inspect `app/local_ai.py` and `app/store.py` before designing the bridge, including the system prompt and message-role handling.
4. Add a draft/preview composer and explicit Approve & Send / Cancel controls.
5. Implement visible, user-approved sending through the active WebView2 host.
6. Add a user-initiated Capture Reply action and pass captured content to Command AI with an untrusted-content boundary.
7. Test cancellation, duplicate-send prevention, UI responsiveness, browser close/reopen, and existing Ollama behavior.

## 2026-12-06 — Local Command AI runtime and remote-agent bridge initialized

- User confirmed the Windows desktop app launches successfully.
- User confirmed the app's START control launches its own local Ollama server with `OLLAMA_NO_CLOUD=1`.
- Local Command AI uses Qwen3:8b through the loopback Ollama API; the user confirmed it responds in the dashboard chat.
- Registered ChatGPT as a remote planning/development/review agent operating through the GitHub connector during active ChatGPT sessions. It is not an always-on/background agent.
- Initialized mailbox conventions under `memory/INBOX` and `memory/OUTBOX` for future manual message exchange.
- Confirmed that only the user can grant authority.

## 2026-12-06 — Browser communication design and Playwright package installation

- User requested a controlled communication channel between local Command AI and the active ChatGPT conversation.
- Confirmed the existing dashboard is Tkinter; PySide6, PyQt6, and PyQt5 were absent in the user's package check.
- User installed Playwright 1.65.3 and greenlet 3.5.6. This package installation did not itself install or launch a Playwright browser.
- Agreed the browser should be integrated into the dashboard and messaging must require user approval.
- Clarified that Playwright controls a browser but does not embed it inside Tkinter; a separate native browser host was needed.

## 2026-12-06 — WebView2 BrowserHost milestone

- User successfully built a .NET 10 WinForms WebView2 host using WebView2 package 1.0.4370.26.
- Installed WebView2 Runtime observed as 158.0.4370.61.
- User confirmed standalone browser launch, visible ChatGPT page, interactive conversation, embedded placement over the AI Agents tab, and 80% zoom.
- Window placement issue was fixed by selecting the exact BrowserHost window title; DPI alignment uses DpiUnaware to match the Tkinter coordinate space.
- Build succeeded with one non-fatal WindowsBase reference warning.
- Sidebar layout remains unresolved; no CSS patch has been applied.
- The two-way message bridge remains unimplemented.
- See [BrowserHost test log](../docs/BROWSERHOST-WINDOWS-TEST-LOG.md) and [browser bridge design](../docs/CHATGPT-BROWSER-BRIDGE.md).
