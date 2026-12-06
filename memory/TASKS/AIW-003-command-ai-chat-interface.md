# AIW-003 — Main-page Command AI Chat Interface

**Status:** prototype created locally; repository integration pending  
**Owner:** unassigned  
**Created:** 2026-12-06  
**Updated:** 2026-12-06  
**Priority:** high

## Goal
Add a persistent Command AI chat panel to the main AI Workstation dashboard so the user can issue instructions, ask questions, assign work, and monitor responses without leaving the main page.

## Acceptance criteria
- [ ] Chat panel is visible on the main dashboard.
- [ ] User can enter and send messages.
- [ ] Chat history persists locally and is associated with the correct project/session.
- [ ] UI clearly distinguishes local placeholder mode from a connected live provider.
- [ ] No provider call occurs until a provider is explicitly configured and authorized.
- [ ] Chat cannot execute commands or access resources unless the permission system explicitly authorizes the action.
- [ ] Existing Stage 1 task persistence and lifecycle behavior remain intact.
- [ ] Every launch begins Stopped; no automatic resume or background startup.
- [ ] Tests cover message persistence and startup safety.
- [ ] Windows runtime behavior is verified before marking the feature complete.

## Current prototype
A separate local Tkinter prototype was generated in AI_Workstation_Desktop_Prototype.zip. It demonstrates the main-page chat layout and local message history. It is not committed as the production app and has not been run on the user's Windows PC.

## Integration constraints
- Preserve the existing app/main.py and app/store.py Stage 1 foundation; do not overwrite it with the standalone prototype.
- Reuse or extend the existing SQLite store rather than creating conflicting databases.
- Keep all provider, agent, network, file, drive, software, hardware, and SDR access disabled until separately implemented and authorized.

## Next action
Implement the chat panel within the existing Stage 1 application, extend the store with message history, add tests, and verify on Windows.
