# Shared Project State

**Project:** AI Workstations  
**Last updated:** 2026-12-06  
**Overall status:** Requirements, architecture, shared-memory protocols, orchestration rules, and initial schemas documented; application implementation not started.

## Mission
Build a user-controlled, manually launched AI Workstation. Its local Command AI manages cloud and local agents, delegates jobs according to task size, coordinates independent and dependent work, and uses GitHub as durable shared memory.

## Non-negotiable constraints
- Manual start only. No Windows auto-start, scheduled tasks, unattended services, or silent background launch.
- Visible Pause, Resume, and Stop controls; Resume requires explicit user action.
- Permissions are deny-by-default, scoped, visible, and revocable.
- No secrets or sensitive personal information in this public repository.
- No destructive overwrite or conflicting agent writes without safe reconciliation.
- Report planned, attempted, tested, and verified work accurately.

## Multi-agent operating model
- **Command AI / Manager:** creates parent jobs and task DAGs, chooses team size, assigns work, monitors progress, and consolidates results.
- **Worker / Builder:** performs scoped tasks and supplies artifacts plus evidence.
- **Verifier / Reviewer:** independently checks requirements, correctness, tests, and regressions.
- **Fixer / Corrector:** addresses review findings and returns work for re-verification.

Use the smallest effective team: one agent for small tasks; worker plus verifier where assurance matters; multiple workers for independent workstreams; all eligible agents only when safe partitioning and capacity justify it. Dependencies gate downstream dispatch. Concurrency, cost, quota, retry, deadline, and hardware limits apply.

## Current milestone
Define and initialize shared memory and multi-agent orchestration contracts.

## Verified completed
- GitHub project specification, architecture, decisions, and progress log exist.
- Shared-agent-memory design and initial operational records exist.
- Command AI delegation, worker/verifier/fixer roles, parallel scheduling, dependency graphs, and correction/re-verification loop are documented.
- Initial JSON Schema contracts exist for jobs, tasks, agents, verification reports, and audit events.
- Orchestration rules and provider-neutral agent adapter contract are documented.

## Not implemented
- Desktop application or executable.
- JSON Schema validation integrated into the application.
- Automated GitHub memory adapter.
- Agent authentication/registration workflow.
- Task leases/heartbeat and automated conflict resolution.
- Command AI task planner, DAG scheduler, dispatcher, and concurrency controls.
- Automated worker/verifier/fixer execution and review loop.
- Provider adapters and autonomous orchestration.

## Next actions
1. Choose application language and desktop framework.
2. Define and implement lifecycle state machine and permission enforcement.
3. Implement schema validation and persistent task/checkpoint storage.
4. Implement GitHub shared-memory adapter and safe synchronization.
5. Build Command AI planner, DAG scheduler, and bounded dispatcher.
6. Add worker, verifier, and fixer adapters with re-verification.
7. Connect agents incrementally and test safe parallel handoffs.

## 2026-12-06 interface update
- Existing Stage 1 Tkinter desktop foundation is committed under app/ with local SQLite task persistence and lifecycle controls; Windows runtime verification remains pending.
- A separate local chat-focused UI prototype was generated as AI_Workstation_Desktop_Prototype.zip. It demonstrates the user's confirmed requirement for a main-dashboard Command AI chat panel and local chat history.
- The chat prototype is not yet committed or integrated. It is a demo only: no provider, agents, task execution, hardware/network access, or SDR integration.
- Preserve the existing Stage 1 app and integrate the chat panel into it without discarding its store/lifecycle implementation.

## Next interface actions
1. Integrate the main-page Command AI chat panel into the existing app/main.py and app/store.py architecture.
2. Add tests for chat-history persistence and safe startup state.
3. Verify the interface on the user's Windows PC before marking it runtime-tested.


## 2026-12-06 — Local Command AI runtime verified; remote agent bridge initialized
- User confirmed the Windows desktop app launches successfully.
- User confirmed the app's START control launches its own local Ollama server successfully; the server is configured with OLLAMA_NO_CLOUD=1.
- Local Command AI uses Qwen3:8b through the loopback Ollama API. The user confirmed it responds in the dashboard chat.
- Registered ChatGPT as a remote planning/development/review agent operating through the GitHub connector during active ChatGPT sessions. It is not an always-on/background agent and cannot directly message the local model outside the shared records.
- Initialized mailbox conventions under memory/INBOX and memory/OUTBOX for future manual message exchange.
- **Not yet implemented:** local GitHub sync adapter, mailbox UI/actions, automated polling, agent authentication/leases, and direct live ChatGPT-to-Ollama communication.
- **Next:** implement a manual Sync with GitHub action in the desktop app. It should fetch approved project state and inbox messages, show them to Command AI, and allow the user to review/approve outgoing messages before committing. No auto-sync or background polling.
