# Community Governance and Founder Stewardship

**Status:** Approved product direction / proposed governance specification. Not implemented.
**Date:** 2026-12-06

## Core model

The network is intended to be a community-powered resource, not a private network in which the founder owns or controls every participant's computer or contribution.

Use **community participation with founder-led platform stewardship and decentralized operation**:

- The founder remains the original creator, lead architect, and primary maintainer of the platform.
- The shared network is built and sustained by participating members. Its long-term governance should include meaningful community input rather than depending on the founder's unilateral discretion for every network-wide decision.
- Each participant retains ownership and control of their own computer, connection, data, hardware, and contributed resources.
- Network-wide coordination must not become a mechanism for accessing or controlling member devices without permission.

This is an approved direction for product design. It does not establish a legal ownership structure, cooperative, nonprofit, or other entity. Those questions require separate research and an explicit decision before public launch.

## Founder responsibilities and authority

The founder's platform-steward role includes:

- Maintaining the core software, architecture, documentation, official releases, and security response process.
- Coordinating development, testing, network health, and shared technical standards.
- Publishing proposed network-wide policies and explaining their effects.
- Managing official release signing and staged rollouts, with rollback and recovery procedures.
- Responding to reported abuse, vulnerabilities, compromised nodes, and network incidents.
- Helping members diagnose problems when they have granted the necessary support access.
- Holding the exclusive founder-only authority to change configurable AI operating policies and limits through authenticated instructions to the Command AI, without requiring governed agents to approve or vote on the change.

### Founder control of AI operating limits

Only the founder, using a designated authenticated founder identity, may instruct the Command AI to change platform-level system and agent limits when the founder identifies a problem or wants different behavior. This is a reserved founder privilege, not a permission available to other administrators, members, or node owners. It cannot be delegated or transferred. Examples include agent concurrency, task budgets and retry limits, roles and assignments, CPU/GPU ceilings, and access scopes on the founder's own devices.

The Command AI should explain material effects, clarify ambiguous scope, apply the authorized change, log who requested it and what changed, and verify the result. AI agents may provide warnings and recommendations, but they do not have veto authority over a valid founder instruction. No agent may impersonate the founder, grant itself permissions, or erase the audit trail.

This founder authority applies to platform-level AI policy and to resources the founder owns or administers. Other members may control their own node settings and decide what resources they contribute, but they do not receive the founder's Command AI override authority. It does not override another participant's local control: a member's device, private data, bandwidth, hardware, and contributed resources remain subject to that member's permissions. Members must explicitly delegate any support or elevated access, and may revoke it.

The founder's ability to change configurable limits does not remove legal, physical, provider, or technical constraints. The platform must identify those constraints rather than pretending an override succeeded. The founder also retains a direct, reliable ability to pause or stop the AI system.

The founder may administer platform membership and protect the shared network, including temporarily isolating a node when there is credible evidence of compromise or active harm. Such actions must be authenticated, logged, attributable, proportionate, and subject to a documented review/appeal process.

Founder status does not create hidden access to member devices, private files, credentials, local accounts, private LANs, or unrestricted remote execution. Support access must be explicitly delegated by the affected member, scoped to specific actions, and revocable.

## Community participation

As the network grows beyond trusted friends, introduce transparent community processes for decisions that materially affect participants.

Potential community-governed topics include:

- Network-wide participation rules and acceptable-use policies.
- Shared service standards and interoperability requirements.
- Community funding, donations, fees, or shared operating expenses, if any are later proposed.
- Public gateway contribution standards and transparency reporting.
- Community moderation, dispute handling, and appeal procedures.
- Major changes to the network's public participation model.

The exact voting or representation mechanism is intentionally undecided. Evaluate practical options (member proposals, elected representatives, working groups, or member votes) during the regional-pilot stage. Do not imply that a voting system exists until it is designed, documented, and implemented.

## Member rights and responsibilities

Every node owner must be able to:

- Decide whether to join, what to contribute, and which services to use.
- Set and change limits for their bandwidth, compute, storage, files, devices, and gateway resources.
- See active peer access, data transfers, resource use, and delegated support sessions.
- Revoke a permission, disconnect, or leave the network.
- Keep using their own computer and local applications without artificial restrictions imposed by network membership.
- Receive clear notice of material policy or software changes.
- Report abuse or security problems and use a documented dispute/appeal path.

Participation does not grant a member access to another member's private resources. Shared access is always opt-in, scoped, authenticated, and revocable.

## Decision boundaries

Keep three kinds of authority separate:

1. **Local owner authority:** Each member controls their own device, data, network connection, hardware, and resource contributions.
2. **Platform stewardship:** The founder and maintainers develop, secure, release, and support the platform. They cannot bypass local owner permissions.
3. **Community governance:** Participating members gain transparent input into shared network rules and decisions as the public network matures.

A community policy cannot silently override a member's local security boundary. A local owner cannot use their node to violate shared network rules. The platform must enforce both boundaries.

## Transparency, security, and accountability

- Authenticate and log administrative and moderation actions.
- Record the actor, target, scope, reason, timestamp, and outcome for consequential actions.
- Provide notice and a review path for suspensions or restrictions, except where immediate temporary action is necessary to contain an active security incident.
- Use signed releases, staged deployment, backups, and rollback.
- Publish clear policy changes and security advisories.
- Minimize collection of personal data; never publish private member data, credentials, private network details, or sensitive operational logs to the public repository.
- Provide a way for members to inspect and revoke delegated access.
- Do not create hidden founder backdoors or undocumented remote-control mechanisms.

## Rollout

1. **Private prototype:** Founder controls the development environment; only the founder's own devices participate.
2. **Trusted-friends pilot:** Each friend opts in, controls their node, and can inspect/revoke shared permissions. Governance is transparent and lightweight.
3. **Regional pilot:** Publish draft participation rules, incident procedures, gateway standards, and a community feedback process. Test dispute and appeal handling.
4. **Public network:** Establish and document a durable governance model, legal/organizational structure if needed, transparent operating costs, community representation, and accountability before broad onboarding.

## Open decisions

Do not assume or announce answers to these until separately researched and approved:

- Legal entity and ownership of trademarks, code, infrastructure, and community funds.
- Whether the network is operated as a cooperative, nonprofit, foundation, association, or another structure.
- Community membership eligibility and voting/representation rules.
- Who can propose, approve, and reverse network-wide policy changes.
- Funding, compensation, gateway cost sharing, and financial transparency.
- Jurisdiction-specific liability, privacy, telecom, ISP, and consumer-protection obligations.

## Implementation status

This document records product and governance requirements only. No community voting system, membership portal, legal entity, public moderation system, or network governance software has been implemented.
