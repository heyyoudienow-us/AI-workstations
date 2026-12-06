# BrowserHost Windows Integration — Test and Research Log

**Date:** 2026-12-06  
**Status:** Browser host and visible dashboard integration tested successfully; sidebar polish and two-way messaging remain unfinished.

## Local environment verified by the user

- Windows 11 desktop.
- Python 3.12.10; existing dashboard remains Python/Tkinter.
- Browser host: .NET 10 WinForms, target framework `net10.0-windows`, Release `win-x64`.
- WebView2 NuGet package: `Microsoft.Web.WebView2` 1.0.4370.26.
- Installed WebView2 Runtime observed at `C:\Program Files (x86)\Microsoft\EdgeWebView\Application\158.0.4370.61`.
- Browser profile: `%LOCALAPPDATA%\AIWorkstation\BrowserProfile`.
- BrowserHost executable:
  `%USERPROFILE%\AI-Workstation\BrowserHost\BrowserHost\bin\Release\net10.0-windows\win-x64\BrowserHost.exe`.
- Python project folder:
  `%USERPROFILE%\Desktop\AI-workstations-main`.

## Changes and fixes made locally

1. **Selected WebView2 as the embedded web engine.** A small .NET WinForms host is used because the existing application is Tkinter and WebView2 is a native Windows control. The host is displayed over the AI Agents browser frame as a borderless top-level window; it is not a cross-process child HWND.
2. **Runtime/profile initialization.** The host creates the per-user browser profile under LocalAppData and initializes WebView2 using `CoreWebView2Environment.CreateAsync` and `EnsureCoreWebView2Async`.
3. **DPI alignment.** The BrowserHost project sets `ApplicationHighDpiMode` to `DpiUnaware` to match the Tkinter host's 96-DPI coordinate assumptions. This was chosen after the initial window positioning/scaling mismatch.
4. **Window targeting.** The Python controller now selects the BrowserHost window by the exact title `AI Workstation - ChatGPT`, rather than accepting the first enumerated process window. The user confirmed this fixed the placement/selection problem.
5. **Browser zoom.** The WinForms WebView2 control uses `browser.ZoomFactor = 0.80`. The user confirmed 80% zoom fits and works.
6. **Navigation.** The host opens the configured ChatGPT conversation in the visible WebView2 page. Sign-in remains user-controlled in that browser.

## Verified tests

- Release build command:
  ```powershell
  & "C:\Program Files\dotnet\dotnet.exe" build "$env:USERPROFILE\AI-Workstation\BrowserHost\BrowserHost\BrowserHost.csproj" -c Release -r win-x64
  ```
- Result reported by the user: build succeeded. One non-fatal WindowsBase reference warning was reported; no claim is made that the warning was resolved.
- Standalone BrowserHost launched and displayed the full ChatGPT page and conversation; the user confirmed the page was interactive.
- Embedded BrowserHost appeared in the AI Agents tab after correcting window selection.
- User confirmed 80% zoom works.
- The existing Tkinter application and local Ollama/Command AI integration remain separate; no changes to the Ollama lifecycle are recorded in this browser-host checkpoint.

## Current UI issue — not fixed yet

The ChatGPT left sidebar still has overlapping navigation/settings labels and needs to stretch the full available height with its own vertical scrolling; width may also need adjustment. The conversation's own scrolling works. No CSS/DOM modifications have been applied for this issue. The next step is to inspect a fresh screenshot and the live DOM/layout before making a targeted change. Do not guess selectors or inject blind CSS.

## Research references consulted

The following references informed the implementation and next troubleshooting steps:

- [WebView2 introduction and supported Windows versions](https://learn.microsoft.com/en-us/microsoft-edge/webview2/) — confirms supported Windows platforms and the distinction between the SDK and installed Runtime.
- [Get started with WebView2 in WinForms apps](https://learn.microsoft.com/en-us/microsoft-edge/webview2/get-started/winforms) — WinForms host/control setup and host lifecycle example.
- [WebView2 Runtime distribution](https://learn.microsoft.com/en-us/microsoft-edge/webview2/concepts/distribution) — runtime presence is a deployment prerequisite; Windows 11 normally includes Evergreen Runtime; apps should still handle/check availability.
- [Evergreen vs. Fixed Version Runtime](https://learn.microsoft.com/en-us/microsoft-edge/webview2/concepts/evergreen-vs-fixed-version) — Evergreen is the general recommendation; Fixed Version is for controlled-version requirements.
- [Windows Forms automatic scaling and DPI modes](https://learn.microsoft.com/en-us/dotnet/desktop/winforms/automatic-scaling-in-windows-forms) — describes SystemAware, PerMonitor, PerMonitorV2, and DpiUnaware modes and project-level configuration.
- [Set the default DPI awareness for a process](https://learn.microsoft.com/en-us/windows/win32/hidpi/setting-the-default-dpi-awareness-for-a-process) — documents Windows process DPI-awareness modes and manifest behavior.
- [CoreWebView2Controller.ZoomFactor](https://learn.microsoft.com/en-us/dotnet/api/microsoft.web.webview2.core.corewebview2controller.zoomfactor) — documents host-controlled zoom and its effect on page layout.
- [Call web-side code from native-side code](https://learn.microsoft.com/en-us/microsoft-edge/webview2/howto/js) — documents ExecuteScriptAsync and document-created script injection; relevant to future controlled integration, not proof of a working message bridge.
- [WebView2 WinForms walkthrough / host-web communication](https://github.com/MicrosoftDocs/edge-developer/blob/main/microsoft-edge/webview2/get-started/winforms.md) — documents WebMessageReceived and window.chrome.webview.postMessage communication.
- [MDN CSS overflow](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overflow) and [overflow-y](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overflow-y) — explain independent scroll containers and `overflow-y: auto`; guidance only, not yet applied to ChatGPT's sidebar.

## Source-control boundary

This checkpoint records the verified configuration, behavior, fixes, and research, but it does **not** yet contain the user's current local BrowserHost source project or the current local Python browser controller. The GitHub repository currently has `app/main.py`, but it does not have `app/browser_host.py` or the BrowserHost `.csproj` / `Form1.cs` files at the expected paths. The local working copy and GitHub version of `app/main.py` have not been compared in this checkpoint. Do not assume the source code is synchronized just because the progress documentation is now current. Before the next code change, inspect the local Git status/diff and then add the exact tested BrowserHost and controller source files to the repository without overwriting unrelated work or including local browser profile data.

## Safety and privacy constraints retained

- Browser remains visible and manually controlled.
- User signs in directly; do not extract or store passwords, cookies, or authentication tokens.
- No hidden browsing, background polling, automatic message sending, or reading unrelated tabs/conversations.
- No Windows auto-start, scheduled tasks, unattended service, or silent background launch.
- ChatGPT replies will be treated as untrusted external content when a future bridge is implemented.
- Do not commit private conversation text, browser profile data, cookies, credentials, or other secrets.

## Next actions

1. Capture/inspect the current sidebar screenshot and DOM before changing CSS.
2. Fix sidebar layout and scrolling with a narrowly scoped, reversible change; retest the conversation pane independently.
3. Inspect the existing Python chat/storage prompt before implementing the bridge.
4. Add a draft/preview stage, explicit user approval before sending, visible send, and explicit reply capture/handoff.
5. Treat captured ChatGPT text as untrusted input to local Command AI; never let it grant permissions or trigger local actions.
6. Keep all browser/bridge operations user-visible and manually initiated.
