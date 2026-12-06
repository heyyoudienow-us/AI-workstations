# Local-First Command AI Architecture

## Decision
- Command AI's normal operating mode is local and offline-first.
- A local model runtime will provide inference on the user's Windows PC. The first runtime candidate is Ollama because it supports native Windows operation and NVIDIA RTX 30-series GPUs.
- The user's current hardware baseline is Intel Core i9-9900K, NVIDIA RTX 3060 12 GB, and 31.9 GB system RAM.
- Model selection must be validated against available VRAM/RAM and measured performance before choosing a default. Start with a quantized model suitable for 12 GB VRAM; do not assume every layer will fit in VRAM.
- Internet is required for initial runtime/model acquisition and updates; ordinary inference should work offline after setup.

## Cloud boundary
- Cloud AI is optional and explicitly user-invoked. No automatic cloud fallback, background upload, or silent transmission of prompts, chat history, files, telemetry, or hardware data.
- The ChatGPT web/app conversation can serve as the user's cloud assistant for design, research, coding guidance, and project maintenance.
- The user's ChatGPT Free message allowance is not an API credential or an API credit balance. The desktop app cannot directly consume this ChatGPT conversation's Free allowance through the OpenAI API.
- The existing OpenAI Responses API adapter is therefore an optional API provider, not the mechanism for reusing ChatGPT Free messages. It must remain disabled unless the user explicitly configures and enables it.

## Manual-start and lifecycle requirements
- Preserve the user's absolute manual-start-only requirement: no Windows startup registration, scheduled task, unattended service, or silent background launch.
- Runtime startup must be initiated only by the user's explicit Start action (or a separately confirmed setup action).
- Prefer a portable/standalone runtime arrangement over an installer that automatically launches or registers background startup behavior, unless that behavior can be positively disabled and verified.
- Stop must shut down the locally launched runtime process cleanly; Pause must stop task generation/dispatch without silently continuing work. Runtime lifecycle behavior must be tested before enabling it.
- The app starts Stopped after every launch, including after an unexpected prior exit.

## Privacy and permissions
- Local model requests remain on localhost and are not sent to a cloud provider.
- Provider selection and cloud consent must be visible in the dashboard.
- Cloud requests must be separately confirmed and disclose exactly what context will be sent.
- No local model or provider may execute commands, read arbitrary files, control hardware, grant permissions, or dispatch agents until those capabilities are separately implemented behind explicit, auditable permissions.

## Implementation sequence
1. Inspect the existing app/provider interfaces and add a local provider adapter for the local runtime's localhost API.
2. Add provider selection with Local as the default and Cloud API disabled by default.
3. Add a manual runtime lifecycle controller that starts and stops only a child process owned by the app; do not add auto-start or a Windows service.
4. Add setup/model-download guidance as an explicit user action; do not download large models without confirmation.
5. Test offline inference, process shutdown, no-network behavior for local mode, chat persistence, and cloud-consent boundaries.
6. Benchmark suitable quantized models on the user's RTX 3060 12 GB / 32 GB RAM before selecting a default.

## Current status
- Architecture decision recorded; implementation is not complete.
- Existing OpenAI API chat adapter exists but returned HTTP 429 because the API organization has no remaining credits.
- No local runtime or model installation has been performed by this project.
- No tests or Windows runtime verification of a local provider have been performed.

## References
- Ollama Windows documentation: https://github.com/ollama/ollama/blob/main/docs/windows.mdx
- Ollama GPU support: https://github.com/ollama/ollama/blob/main/docs/gpu.mdx
- OpenAI billing separation: https://help.openai.com/en/articles/9039756-managing-billing-for-chatgpt-and-the-api-platform