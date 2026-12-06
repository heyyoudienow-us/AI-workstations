# Command AI Outbox

The local Command AI writes questions, progress reports, findings, and handoffs here for remote agents such as ChatGPT.

Use one Markdown file per message with a sortable UTC timestamp and short topic. Include:
- Message ID
- From agent ID
- To agent ID
- Created UTC timestamp
- Related task ID, if any
- Status: draft, ready_for_review, approved_to_send, or sent
- Summary, evidence, blockers, and exact question or requested action

The desktop app must show the draft to the user and require approval before publishing it to the public GitHub repository. Never include secrets, private conversation text, or sensitive personal information.
