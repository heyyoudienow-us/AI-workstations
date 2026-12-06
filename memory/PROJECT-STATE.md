# Shared Project State

**Project:** AI Workstations  
**Last updated:** 2026-12-06  
**Overall status:** Windows Tkinter dashboard and local Ollama chat are working in the user's environment; shared-memory conventions are initialized; remote-agent browser bridge is in design, not implemented.

## Mission
Build a user-controlled, manually launched AI Workstation. Its local Command AI manages local and remote agents, delegates jobs according to task size, coordinates independent and dependent work, and uses GitHub as durable shared memory.

## Non-negotiable constraints
- Manual start only. No Windows auto-start, scheduled tasks, unattended services, or silent background launch.
- Visible Pause, Resume, and Stop controls; Resume requires explicit user action.
- Permissions are deny-by-default, scoped, visible, and revocable.
- Command AI may request authority but only the user can grant it; agents cannot grant themselves permissions or bypass approval.
- No secrets, credentials, private chat transcripts, or sensitive personal information in this public repository.
- No destructive overwrite or conflicting agent writes without safe reconciliation.
- Report planned, attempted, tested, and verified work accurately.
- Browser automation must be visible and user-controlled; no hidden monitoring or unattended message sending.

## Multi-agent operating model
- **Command AI / Manager:** creates parent jobs and task DAGs, chooses team size, assigns work, monitors progress, and consolidates results.
- **ChatGPT Remote Agent:** session-based external reasoning, research, architecture, coding, troubleshooting, and independent review through the active ChatGPT session and approved shared records.
- **Worker / Builder:** performs scoped tasks and supplies artifacts plus evidence.
- **Verifier / Reviewer:** independently checks requirements, correctness, tests, and regressions.
- **Fixer / Corrector:** addresses review findings and returns work for re-verification.

Use the smallest effective team: one agent for small tasks; worker plus verifier where assurance matters; multiple workers for independent workstreams; all eligible agents only when safe partitioning and capacity justify it. Dependencies gate downstream dispatch. Concurrency, cost, quota, retry, deadline, and hardware limits apply.

## Verified local environment
- User's Windows app is a Tkinter desktop application (app/main.py), not a Qt application.
- app/main.py currently imports Tkinter and the existing local AI / SQLite store modules.
- User previously confirmed the dashboard launches, its START control launches its own Ollama server with OLLAMA_NO_CLOUD=1, and local Qwen3:8b chat responds.
- User checked browser/UI packages: PySide6, PyQt6, PyQt5, Playwright, and Selenium were initially absent.
- On 2026-12-06 the user successfully installed Python packages playwright==1.65.3 and greenlet==3.5.6 using pip.
- The pip output confirms package installation only. A Playwright browser binary has not yet been installed or launched.
- No embedded browser component has been added to the Tkinter app.

## Browser-based ChatGPT bridge — agreed design
The user wants the exact ChatGPT conversation at:
https://chatgpt.com/c/6b15bedd-eb78-83ea-a75b-1e945ece3d64

The intended experience is a browser integrated into the AI Workstation dashboard, not a browser shortcut the user must operate separately. The browser should display the user's authenticated ChatGPT conversation and provide a controlled communication channel between ChatGPT and local Command AI.

Important technical distinction:
- Playwright is browser automation/control; it does not itself embed a browser inside Tkinter.
- A true embedded browser in the Tkinter dashboard requires a separate embeddable browser component/host (for example, Microsoft Edge WebView2 with an appropriate Python/Tkinter integration) or a carefully designed visible companion-browser window. The implementation path must be tested before promising a fully embedded view.
- The app must not extract, copy, or hardcode the user's password or session cookies. Authentication should occur directly in the visible browser using the user's own sign-in.
- Browser messaging must be visible, manually initiated, and gated by user approval before sending. Incoming replies should be shown to Command AI only through an explicit, auditable handoff.
- The conversation URL alone does not grant Command AI access to ChatGPT messages or internal APIs. Page interaction and message extraction must be designed and tested against the actual UI and applicable service constraints.
- No hidden browser operation, background polling, automatic sending, or unattended chat activity.

## Current implementation status
- **Implemented locally:** Tkinter dashboard; local Ollama lifecycle integration; local Qwen3:8b chat; Playwright Python package installed.
- **Documented in GitHub:** shared agent roles, memory/mailbox conventions, approval model, and browser bridge design.
- **Not implemented:** browser installation/launch; embedded browser panel; Playwright automation code; ChatGPT page interaction; two-way message bridge; GitHub sync adapter; mailbox UI; task DAG scheduler; agent authentication/leases; autonomous task execution.
- Existing app must be preserved. Do not replace Tkinter or disturb the working Ollama START/STOP behavior while adding communications.

## Next actions
1. Inspect the full Tkinter UI structure and identify a safe place for an AI Communications section.
2. Decide and test the embedded-browser host for Tkinter; compare WebView2 integration with a visible Playwright-controlled companion browser.
3. Install only the required browser runtime after confirming the chosen approach.
4. Implement visible, manual navigation to the exact ChatGPT conversation.
5. Prototype user-approved outgoing messages and explicit incoming-reply handoff.
6. Add audit records and GitHub shared-memory sync without background polling.
7. Test startup, shutdown, authentication persistence, UI responsiveness, and approval enforcement on the user's Windows PC.

## 2026-12-06 — Local Command AI runtime and remote-agent bridge initialized
- User confirmed the Windows desktop app launches successfully.
- User confirmed the app's START control launches its own local Ollama server successfully; the server is configured with OLLAMA_NO_CLOUD=1.
- Local Command AI uses Qwen3:8b through the loopback Ollama API. The user confirmed it responds in the dashboard chat.
- Registered ChatGPT as a remote planning/development/review agent operating through the GitHub connector during active ChatGPT sessions. It is not an always-on/background agent and cannot directly message the local model outside shared records.
- Initialized mailbox conventions under memory/INBOX and memory/OUTBOX for future manual message exchange.
- The user and ChatGPT agreed that Command AI can request authority, but only the user can grant it.

## 2026-12-06 — Browser communication design and Playwright package installation
- User requested that Command AI and ChatGPT communicate through the user's exact ChatGPT conversation URL.
- Confirmed the existing desktop application is Tkinter; PySide6, PyQt6, and PyQt5 were absent in the user's package check.
- User successfully installed Playwright 1.65.3 and greenlet 3.5.6. This is a package installation, not proof that a browser runtime or browser panel exists.
- Agreed target: an AI Communications section integrated into the Workstation dashboard, showing the authenticated ChatGPT conversation and enabling manually approved two-way handoffs.
- Clarified that Playwright controls a browser but does not embed it in Tkinter; an embedded view needs a separate browser-host component such as WebView2. The embedding strategy remains to be selected and tested.
- No browser code, browser binary, ChatGPT page automation, or message bridge has been implemented yet.