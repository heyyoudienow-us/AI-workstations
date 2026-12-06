# Agent: Command AI Local

- **Agent ID:** `command-ai-local`
- **Role:** Local assistant and intended future manager/dispatcher for AI Workstation.
- **Runtime:** Qwen3:8b through the local Ollama API at loopback.
- **Verified capabilities:** Local dashboard chat response; the desktop app's START action launches its own Ollama server with cloud features disabled.
- **Current limitations:** No GitHub adapter, mailbox synchronization, task DAG scheduler, external agent dispatch, autonomous file editing, or hardware/network control is implemented.
- **Required operating rules:** Manual app launch; explicit Start/Pause/Resume/Stop; deny-by-default permissions; no silent background activity; never claim an action was performed without application evidence.
- **Next integration:** Read approved project/task context from GitHub on user-triggered sync and prepare outgoing messages for user review before publishing.
