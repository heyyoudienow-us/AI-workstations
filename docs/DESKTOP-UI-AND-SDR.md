# Desktop Interface and SDR Expansion

**Status:** Approved requirements / design specification. Not implemented.
**Date:** 2026-12-06

## User-approved direction

Build the AI Workstation as a Python-based Windows desktop application with a graphical interface. The user wants:
- A main dashboard with clear status and progress.
- Visible Start, Pause, Resume, and Stop controls. Start and Resume are always manual actions.
- A preview/workspace window for viewing relevant output, previews, logs, or artifacts.
- Tabs that show what work is being done, which agents are working, task status, verification, and blockers.
- A modular architecture that can support software-defined radio (SDR) hardware and future SDR-based applications.

## Proposed desktop technology

Use Python for the application and orchestration logic. Evaluate a native-feeling Python desktop UI framework (initial candidate: PySide6 / Qt) before implementation. Do not treat the framework choice as final until a small UI prototype is reviewed.

Keep the UI separate from core services so the orchestration engine can be tested without the window and the UI can be changed without rewriting agent logic.

## Proposed interface layout

- **Dashboard:** overall system state, active jobs, progress, resource usage, provider/agent health, and recent events.
- **Tasks:** parent jobs and task dependency view; status, owner, priority, deadlines, and next action.
- **Agents:** available agents, roles (manager/worker/verifier/fixer), capabilities, provider limits, health, and current assignment.
- **Workspace / Preview:** selected task's live output, previewable artifacts, logs, diffs, and review findings. Preview content is isolated; it does not execute automatically.
- **Memory / GitHub:** shared-memory sync status, recent project events, and links to canonical records.
- **SDR:** future module for compatible SDR devices, device status, frequency/spectrum displays, and application-specific workflows when supported hardware and requirements are selected.
- **Settings / Permissions:** explicit per-resource permissions and provider settings. Deny by default.

Tabs should allow the user to inspect concurrent work without losing the main dashboard. The UI should distinguish queued, running, blocked, completed, and independently verified work.

## SDR extensibility

Treat SDR as a future hardware/application capability, not a requirement to buy or connect hardware now. Create a provider-neutral device adapter boundary so future SDR support does not become entangled with the AI agent scheduler.

Before selecting a radio library or device integration, identify the intended SDR hardware and supported operating systems/interfaces. Candidate integrations may include SoapySDR or GNU Radio where appropriate, subject to hardware compatibility and licensing review.

Potential future SDR module boundaries:
- Device discovery and explicit user-authorized connection.
- Device capability registry (frequency range, bandwidth, sample formats/rates, gain controls, transmit/receive support).
- Receive/transmit permission separation; transmit disabled by default and requires explicit user approval.
- Spectrum/waterfall and signal preview components.
- Recording/playback and analysis workflows with clear storage permissions.
- Device-specific adapters isolated from the main application.
- Safety, legal, and radio-regulatory constraints enforced before any transmission capability is enabled.

Do not assume all SDR devices support transmission, do not transmit automatically, and do not implement signal interception or decoding workflows until the intended lawful use case and device are defined.

## Safety and lifecycle requirements

- Manual launch only; no Windows auto-start, scheduled tasks, unattended background service, or silent launch.
- Visible Start, Pause, Resume, and Stop controls.
- Pause stops new dispatch and safely checkpoints active tasks; Resume requires a user click.
- Stop prevents further work until manually restarted.
- File, drive, network, software execution, CPU/GPU, and SDR device permissions are explicit, scoped, visible, and revocable.
- SDR receive and transmit permissions are separate; transmit is deny-by-default.
- Previewing an artifact must not execute it.
- High-impact, destructive, external, or hardware-changing actions require approval.
- Keep secrets and sensitive personal data out of the public GitHub repository.

## Proposed implementation sequence

1. Prototype the Python desktop shell and dashboard; compare PySide6 with alternatives before finalizing.
2. Add the manual lifecycle controller and permission UI before autonomous agent execution.
3. Add task/agent tabs and a read-only preview workspace.
4. Connect persistent state, checkpoints, and GitHub shared memory.
5. Connect the Command AI scheduler and worker/verifier/fixer status feeds.
6. Add provider and resource monitoring.
7. Add an isolated SDR extension interface and a placeholder SDR tab.
8. Implement a specific SDR adapter only after the user chooses hardware and a lawful application.

## Not yet implemented

No desktop UI, preview window, tabs, SDR device adapter, SDR library, hardware connection, or radio functionality has been built or tested. This document records approved direction and proposed architecture only.

## User-approved SDR expansion: transmit, receive, and AI control

The user has clarified that the future SDR subsystem must support both receiving and transmitting, and that the AI should be able to work with and control the radio. This is an approved product direction, not a claim that any radio hardware is currently connected or supported.

### AI-to-radio control model

- The AI may inspect device capabilities, monitor receiver state, analyze permitted signal data, and prepare radio operations within the permissions granted by the user.
- Radio control must go through a dedicated, auditable SDR service/API. Do not give an AI agent unrestricted direct access to the operating system or radio driver.
- Separate permissions for device discovery, receive/tune, recording, signal processing, transmit preparation, and actual transmission.
- Receive and transmit are distinct capabilities. Transmission remains disabled by default and requires an explicit user-enabled permission plus a visible confirmation policy.
- Before transmitting, validate the selected device's capabilities and configured frequency, bandwidth, power, modulation, duty cycle, antenna/device constraints, jurisdictional rules, and required operator authorization. Block operations when required facts or permissions are unknown.
- No autonomous frequency hopping, jamming, impersonation, interference, or transmission outside the user's authorized operating conditions.
- Record operator approvals, AI requests, device settings, start/stop times, and outcomes in a local audit log. Do not put sensitive radio activity or private data in the public GitHub repository.

### Radio-based networking research direction

The user's idea is to explore using radio links to move network data and potentially create an internet-like system. Treat this as a research and prototyping objective, not a settled technical design.

Investigate lawful, technically distinct architectures such as:
- Local radio data links and point-to-point networking.
- Store-and-forward messaging for intermittent connectivity.
- Multi-hop mesh networking, where permitted by the chosen band, protocol, and regulations.
- Gateway designs that bridge an authorized radio network to an existing internet connection.
- Low-rate telemetry and messaging versus higher-throughput data services.

Clearly distinguish a private/local radio network from access to the public internet: a radio network by itself does not create global internet connectivity; an internet gateway or other upstream connection is needed. Explain practical limits such as available spectrum, bandwidth, latency, range, interference, antenna placement, power, terrain, and regulatory restrictions before recommending hardware or protocols.

Do not choose hardware, frequencies, protocols, or transmit power until the user's intended range, data rate, operating locations/jurisdictions, and lawful use case are clarified. No transmission tests without explicit approval and appropriate authorization.

### Future implementation stages

1. Add an SDR tab and mock-device interface to the desktop prototype; no hardware control yet.
2. Define a device-neutral SDR capability and permission API.
3. Research hardware/library compatibility (for example SoapySDR or GNU Radio) against the user's selected hardware.
4. Implement receive-only device support and test it safely.
5. Add transmit preparation, regulatory/configuration checks, explicit user approval, and audit logging.
6. Prototype the user's radio-network concept in a controlled, lawful test environment before considering wider deployment.

## User's clarified primary objective: resilient independent radio network

The user confirms the goal is **both**:
1. An independent network that continues operating locally when ordinary internet service is unavailable.
2. A gateway path that can connect that network to the public internet whenever an upstream connection is available.

This should be treated as a resilient communications/networking subsystem integrated into the AI Workstation, not merely an SDR demonstration.

### Intended operating modes

- **Connected mode:** Local radio-network nodes exchange data and, where configured, reach the public internet through an authorized gateway.
- **Offline mode:** Local nodes continue providing supported local services without internet, such as messaging, file transfer, local status/telemetry, and access to locally hosted resources.
- **Degraded mode:** When links or nodes fail, the network should preserve queued messages and retry or route them over available authorized paths.
- **Store-and-forward:** Messages and data can be retained and delivered when a route becomes available; include expiry, priority, integrity checks, and duplicate handling.

### Architectural direction

Keep network services independent from the SDR hardware adapter. Define modular layers for:
- Radio device drivers/adapters.
- Physical/link layer selected for the chosen hardware and lawful band.
- Network routing/mesh or point-to-point transport.
- Local naming/discovery and authentication.
- Messaging, file transfer, and local services.
- Optional internet gateway with explicit firewalling, routing, and user approval.
- AI monitoring/diagnostics and user-visible network dashboard.

The system should not assume that a radio link can carry ordinary high-speed internet traffic. Compare realistic data rates, latency, range, reliability, antenna requirements, spectrum access, and regulatory conditions. A low-rate resilient messaging network and a higher-throughput local network may require different radios or links.

### Resilience and security requirements

- Local core services must not depend on cloud APIs or public DNS to function offline.
- Cache essential documentation, configuration, and selected user-approved resources locally.
- Encrypt private network traffic where supported and use authenticated nodes; do not treat radio range as a security boundary.
- Provide node identity, key management, revocation, access controls, and audit records.
- Prevent the gateway from unintentionally exposing private local services to the public internet.
- Queue and retry safely across outages; avoid loops, unbounded retries, and duplicate delivery.
- Display connectivity state, reachable nodes, link quality, queue depth, route status, and gateway status.
- AI may diagnose and recommend network changes. Changes affecting routing, firewall rules, radio settings, keys, or transmission require scoped permissions and approval.

### Questions to resolve before selecting radio hardware

Do not pick a radio, antenna, frequency, protocol, or transmit power yet. First establish:
- Intended coverage: property, neighborhood, town, or wider region.
- Expected number of nodes and users.
- Required traffic: text/telemetry, voice, files, or general web traffic.
- Desired data rates and acceptable latency.
- Fixed, mobile, or portable nodes.
- Available power and antenna locations.
- Operating jurisdiction and applicable operator/license requirements.

Prototype the network stack and offline local services using simulated links first. Then select lawful hardware and test with explicit user authorization.

## Expanded product vision: Windows-hosted distributed platform for trusted friends

The user clarified the long-term goal:
- The product should install and run on Windows rather than requiring friends to install a replacement operating system.
- The user currently has Starlink internet and wants their connection to be an optional internet gateway for the network.
- Friends should be able to install the application on their own computers and join a shared network.
- Members may optionally share information, files, AI capabilities, computing resources, and/or internet connectivity with one another.
- The user describes the broader vision as closer to an operating environment/platform than a conventional standalone app.

### Product positioning

Build a Windows-hosted distributed platform / personal network environment. It may provide an integrated desktop shell, dashboard, services, agent orchestration, resource sharing, and network management, while Windows remains the host operating system. Do not require a custom bootable OS or replacement of Windows for the initial product.

Keep core services modular and independently testable. Consider a future optional lightweight Linux appliance or dedicated node only if there is a clear later need; it is not part of the initial Windows product requirement.

### Trusted peer network

Design an opt-in, authenticated peer network in which each installed node has its own identity and owner-controlled permissions.

Possible shareable capabilities, each independently configurable:
- Selected folders/files and shared workspaces.
- Messaging and network services.
- AI agents and explicitly assigned tasks.
- CPU/GPU or other compute capacity, with resource ceilings.
- Internet gateway access through a member's connection (including the user's Starlink connection).
- Approved SDR/radio network links and services.

**No blanket or implicit access:** joining the network must not expose a member's entire computer, private files, credentials, accounts, microphone/camera, or devices. Every share must be scoped, visible, revocable, and logged. Use least privilege, per-peer authorization, encryption, authentication, and clear consent flows. A friend must be able to join without sharing anything beyond the minimum network participation required.

### Optional internet gateway sharing

- A member may advertise an optional gateway service; the owner must explicitly enable it and set limits.
- Other members request access; gateway owner approves/revokes and can set bandwidth, time, device, and traffic limits.
- The gateway must not silently route all traffic or expose private LAN devices. Use explicit routing policies, firewall isolation, and audit visibility.
- Explain that internet sharing can expose the gateway owner to traffic and legal/ISP policy consequences; do not enable by default.
- Starlink is an upstream internet source, not a radio link itself. A gateway can bridge the local peer network to Starlink when configured and online.
- When all upstream internet paths are unavailable, local services and peer-to-peer communications continue where a network path exists, but public internet destinations remain unreachable.

### Installation and trust experience

- Provide a straightforward Windows installer and normal desktop application launch.
- Manual start by default; no Windows auto-start, scheduled task, unattended service, or background agent unless the user later explicitly approves a separately described option.
- First-run setup explains node identity, network membership, what joining does and does not share, and asks for explicit permission per capability.
- Include a visible sharing dashboard showing peers, granted scopes, active transfers, gateway users/usage, agent assignments, and revoke controls.
- Support easy leave/disconnect and immediate revocation of a peer's access.
- Never store passwords or private keys in the public repository; use secure local credential/key storage.

### Terminology

Use "distributed platform", "Windows-hosted network environment", or "personal mesh platform" rather than claiming the first release is a new operating system. The architecture can feel OS-like while remaining an installable Windows application.

## Governance model: founder-led, decentralized operation

The user wants to retain primary control as the founder/project owner, with the ability to oversee, coordinate, diagnose, maintain, and repair the platform. At the same time, connected members should not have arbitrary capability restrictions merely because they joined the network.

Adopt **centralized governance with decentralized operation**.

### Founder / platform administrator authority

The founder's administrative console should support:
- Publish and approve official platform releases, updates, and network-wide policy templates.
- View network health, connected nodes, service status, task queues, agent status, and diagnostic reports.
- Coordinate shared projects and assign tasks to participating agents when the relevant member has opted in.
- Manage network membership, invitations, roles, and platform-level configuration.
- Revoke network credentials or suspend a compromised node from the shared network.
- Request diagnostics and repair actions, with owner approval required for actions that modify another member's machine.
- Maintain recovery documentation, signed releases, backups, and a safe rollback process.

Founder authority governs the shared platform and network membership. It does not silently grant access to a member's private files, credentials, accounts, devices, or unrestricted execution on their PC.

### Member autonomy and capabilities

- Each member retains full ordinary use of their own Windows computer.
- Network membership must not impose artificial CPU/GPU, application, or local-computing restrictions. Shared resource use is controlled by the owner of that machine.
- Members can choose to contribute compute, storage, agents, files, SDR links, or internet gateway capacity; sharing is optional and separately scoped.
- Members can run their own local tasks and services without requiring the founder's computer to be online, subject to their own device and network availability.
- Members can leave the network and revoke permissions. The platform must clearly explain which shared services will stop when they leave.
- A member may grant the founder a delegated support/maintenance role with specific scopes and expiration; no hidden administrator backdoor.

### Failure recovery and safety

- Use decentralized peer communication and local persistence so the founder's PC is not a single point of failure for all local operations.
- Founder console may coordinate when online; elected or configured fallback coordination can be considered later, with transparent authority and audit rules.
- Separate platform-wide policies from each node's local security boundary.
- Require explicit approval for remote code execution, file deletion, OS settings changes, driver installation, firewall/routing changes, radio transmission, and other high-impact actions.
- All administrative actions must be authenticated, authorized, logged, attributable, and revocable.
- Provide health checks, signed update packages, staged rollout, backups, and rollback so the founder can repair the platform without silently taking control of member computers.

### Important distinction

"Do not limit their capabilities" means the platform should not arbitrarily cripple a member's own computer or prevent them from using their own AI agents and applications. It does not mean one member can access another member's private resources without consent. Full participation and strong per-owner permission boundaries are compatible.

## Long-term public objective: community-powered backup internet

The user confirms the long-term ambition is a public network that people around the world can join, providing an alternative/backup connectivity path alongside traditional internet providers.

### Vision

Create a community-powered, distributed communications and connectivity network in which willing participants can contribute:
- Internet gateway bandwidth from connections they control (e.g. home broadband or Starlink).
- Server hosting, compute, and storage capacity.
- Wireless/radio links where lawful and technically appropriate.
- Local services and peer-to-peer communication that continue during upstream outages.

The platform should support a gradual path: private trusted network among friends, then regional pilots, then opt-in public participation. Do not claim this will automatically make internet access free or replace all ISPs. Contributions still incur bandwidth, equipment, electricity, hosting, maintenance, and regulatory costs. The network may reduce dependence on a single provider and improve resilience; pricing and sustainability require a separate model.

### Network architecture goals

- Multiple independently operated gateways with route selection and health checks.
- No single founder computer or data center as a required always-on central point for basic peer operation.
- Local offline services and store-and-forward messaging when public internet paths fail.
- Secure, authenticated nodes and encrypted links.
- Gateway owners explicitly opt in, define traffic/bandwidth limits, and can revoke access.
- Public participants receive scoped access; joining never grants blanket access to a node's private LAN, files, or compute.
- Abuse prevention, rate limiting, node reputation/health signals, incident reporting, and gateway isolation.
- Clear distinction between overlay-network reachability and access to arbitrary public internet destinations.
- AI-managed monitoring and diagnostics, with owner approval for high-impact configuration changes.

### Rollout strategy

1. Prototype a private network between the user's own devices.
2. Add trusted friends as opt-in peers.
3. Test redundant internet gateways and failover using participating connections.
4. Test offline messaging and local services under simulated outages.
5. Conduct a small regional pilot with lawful radio/wireless links where appropriate.
6. Design public onboarding, abuse handling, governance, operating costs, and sustainability before broad release.

### Open technical and policy questions

Before implementation of public gateway routing, research carrier/ISP terms, Starlink terms, local telecommunications and radio rules, privacy/data protection, liability, acceptable use, abuse handling, and whether any commercial or community network obligations apply. Do not assume a subscriber connection can be resold or redistributed without restrictions; confirm terms and permissions for each gateway.

The product remains a Windows-hosted application/platform, not a replacement operating system. It should be installable by ordinary users and run with explicit, owner-controlled permissions.

## Main-page Command AI chat requirement (confirmed 2026-12-06)

The user explicitly wants a Command AI chat window on the main page/dashboard. It must support entering instructions, asking questions, assigning work, and seeing Command AI responses without navigating away from the dashboard. The initial UI may use a clearly labeled local placeholder until a provider is configured; it must never imply that a live AI agent is connected when it is not.

A separate local Tkinter chat-interface prototype has been generated to demonstrate this layout. It is not yet integrated with the repository's existing Stage 1 application. Preserve the current Stage 1 implementation and integrate the chat panel into it deliberately, reusing its persistence and lifecycle code rather than replacing it with the standalone prototype.
