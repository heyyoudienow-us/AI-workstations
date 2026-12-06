# Shared Memory Decisions

## SM-001 — GitHub is the durable shared project memory
All authorized agents use the same canonical project/task records and event history. The Workstation remains the orchestrator and permission authority.

## SM-002 — Read before work, write after milestones
Agents read project state, assigned task, relevant decisions, and recent events before acting. They record concise structured progress, evidence, blockers, and next actions after meaningful work.

## SM-003 — Public repository means public data
Do not store secrets, private conversations, sensitive personal information, or private files in this repository. Repository visibility must not be changed without explicit user approval.

## SM-004 — Conflict-safe writes are mandatory
Use task ownership leases, unique event IDs, and GitHub commit/blob SHA or branch checks. Never blindly overwrite newer shared state.

## SM-005 — Repository records do not grant authority
Every agent needs separately authorized least-privilege access. Workstation permissions govern what an agent may do; an agent cannot grant itself more access by editing memory files.
