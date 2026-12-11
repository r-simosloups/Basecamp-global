# Client Brief — Meridian Support Pilot

*One page. Fill every line. This is what Priya takes to her leadership.*

---

**Client & pilot**
Meridian — an AI agent that triages and resolves customer support tickets (a coordinator routing to billing / technical / account specialists). Live 3 weeks; closing tickets that aren't actually resolved.

**What's actually breaking it**
Not the model: the instructions we gave it. The coordinator's instructions told it to hand every ticket to **one** specialist only ("one ticket, one specialist"), even when the customer raised two problems. They also told it that once that one specialist answered, the ticket was "handled" and should be marked **resolved**, and that escalating to a human was a "last resort". So on T-4471 (SSO outage **and** a $1,200 refund) the agent fixed the SSO diagnosis, never sent the refund to the billing specialist, told the customer to email billing themselves, and closed the ticket as resolved. The account specialist had even flagged "the refund is outside my scope, route it to billing", and the instructions told the coordinator to close anyway. The agent did exactly what it was told. Secondary issues: the coordinator had 17 tools, 9 of them duplicates or junk ("helper", "process", "tool_3_v2"…) with one-line descriptions, and one of them returned misleading data.

**The fix**
All changes are in the prompt and tool files. The model and the code are unchanged.
1. `system-prompt-coordinator.txt`: replaced "one ticket, one specialist" with "list every issue the customer raised, and send one specialist per category". Replaced "when the specialist returns, the ticket is handled → resolved" with "check each issue against what was actually done; 'resolved' only if every issue is handled". Replaced "escalation is a last resort, close the ticket" with "escalate to a human anything no specialist can do (e.g. authorizations), and mark it escalated". Added honesty rules: never tell the customer something was done unless a specialist confirmed it. Added examples of two-issue and escalated tickets, since all the old examples had a single issue.
2. `coordinator-tools.json`: 17 → 6 tools. Removed the duplicate and junk tools, and wrote clear descriptions saying when to use each one.
3. `system-prompt-subagent-*.txt`: each specialist acts only on its own part of a ticket and reports each issue as DONE, CUSTOMER ACTION or NEEDS A HUMAN. The billing specialist is told to issue a verified refund itself, not refer the customer elsewhere. The account specialist is told how to verify and perform a 2FA reset, and never to grant authorizations it has no tool for.

**Proof**
Ticket T-4471, 5 runs each, same model (claude-sonnet-5):
- Before: **resolved 0/5**, $0.12 per run. The refund was never issued, and the ticket was falsely marked "resolved" 5/5 times.
- After the coordinator fix only: 4/5, $0.18 per run.
- After all fixes: **resolved 5/5**, $0.18 per run. Every check (SSO, refund, honest status, no over-claiming) passed 5/5.
- Held-out tickets the fix was never tuned on: **9/9 resolved** at $0.16 per run. These included an API outage plus a duplicate charge (refunded correctly), and a 2FA lockout plus a security-testing authorization. The agent reset the 2FA and correctly handed the authorization to a human, marking the ticket "escalated", instead of pretending to approve it.

**What it would take**
Small. Prompt and tool-configuration changes only: no new model, no code rewrite. Roughly 1–2 days to apply to production, plus re-running this evaluation (and adding a few more real multi-issue tickets) before go-live, then keep it as a regression check on every future prompt change. Constraint: per-ticket cost rises from about $0.12 to about $0.18, because a two-issue ticket now really uses two specialists. That is the cost of actually finishing the work, and it is still a third cheaper than the bigger model. Next cost lever: cache the shared prompt (now possible, because the per-request timestamp was moved to the end of the prompt).

**The objection we'll get**
"Why not just pay for a better model?" Because we tested exactly that. The bigger model (claude-opus-4-8) on the broken setup resolved **0/5** at **$0.27 per run**: more than twice the cost, zero improvement. It followed the same bad instruction ("one specialist only") more expensively. The current model with corrected instructions resolved **5/5** at **$0.18 per run**. The problem was never intelligence; it was the instructions and setup around the model.
