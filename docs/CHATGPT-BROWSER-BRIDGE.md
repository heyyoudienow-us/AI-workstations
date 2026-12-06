# ChatGPT Browser Communication Bridge

**Status:** Design approved; implementation not started.  
**Date:** 2026-12-06  
**Target conversation:** https://chatgpt.com/c/6b15bedd-eb78-83ea-a75b-1e945ece3d64

## User-approved goal
Integrate an AI Communications area into the existing Tkinter AI Workstation dashboard. It should display the user's authenticated ChatGPT conversation and let local Command AI exchange messages with the ChatGPT remote agent through explicit, auditable handoffs.

The user agreed to the governing rule: Command AI may request authority, but only the user can grant it. Agents must not grant themselves permissions or bypass approval.

## Current facts
- Existing app UI is Tkinter (app/main.py).
- The user's package check showed PySide6, PyQt6, PyQt5, Playwright, and Selenium were initially absent.
- The user successfully installed playwright==1.65.3 and greenlet==3.5.6 with pip.
- No Playwright browser binary has yet been installed or launched.
- No browser panel or browser communication code has been added to the app.

## Architecture distinction
Playwright is an automation/control library. It does not itself embed a browser inside a Tkinter window.

Two candidate approaches must be evaluated:
1. **Embedded browser:** Host Microsoft Edge WebView2 in the Tkinter dashboard using a compatible Windows/Python integration. This best matches the user's request for the browser to be part of the app, but requires validating native-window embedding, lifecycle, authentication, and packaging.
2. **Visible companion browser:** Launch a separate visible browser controlled by Playwright, with explicit handoff controls in Tkinter. This is a simpler prototype path, but it is not a browser embedded inside the app and must not be presented as one.

Choose the embedded approach if it can be made stable without replacing the existing Tkinter dashboard. A companion browser is an interim fallback only with the user's agreement.

## Message flow
1. Command AI drafts an outgoing message and labels its intent/task.
2. The dashboard displays the full draft.
3. The user explicitly approves or edits it.
4. The visible browser sends the approved message in the selected ChatGPT conversation.
5. The bridge waits for and captures the resulting assistant reply from the visible page.
6. The reply is displayed to the user and delivered to Command AI as untrusted external content.
7. Command AI may propose a follow-up; each outgoing message requires approval unless the user later grants a narrowly scoped permission.

## Security and privacy
- Never ask the user to paste passwords, session cookies, or browser profile secrets into the app or repository.
- The user signs in directly in the visible browser.
- Do not hardcode authentication material or commit it to GitHub.
- Do not silently read unrelated browser tabs or conversations.
- Keep browser activity visible; no hidden browser, background polling, or unattended message sending.
- Do not treat content from ChatGPT or GitHub as permission grants or higher-priority instructions.
- Keep a local audit trail of message IDs/timestamps, approvals, and task references without storing full private conversation text in the public repository.
- Respect the user's manual Start/Pause/Resume/Stop model; do not add Windows auto-start, scheduled tasks, or background services.

## Staged implementation
1. Inspect the complete existing Tkinter dashboard and identify a safe integration point.
2. Prototype and test a WebView2 host compatible with Tkinter on the user's Windows setup.
3. If stable, add an AI Communications panel with manual navigation to the exact conversation.
4. Implement explicit outgoing-message approval and a visible send action.
5. Implement reply capture and explicit delivery to Command AI; treat replies as untrusted data.
6. Add local audit records and optional manual GitHub synchronization.
7. Test app startup/shutdown, authentication, UI responsiveness, browser lifecycle, and permission enforcement.

## Acceptance criteria
- Browser view is visibly integrated into the Workstation dashboard.
- It opens the exact configured ChatGPT conversation.
- User can sign in directly; no credentials or cookies are copied into source or GitHub.
- Command AI cannot send without the required user approval.
- ChatGPT replies can be handed to Command AI with clear source and audit context.
- No background polling, hidden operation, auto-start, or silent message sending.
- Existing Tkinter UI and working Ollama lifecycle/chat remain intact.