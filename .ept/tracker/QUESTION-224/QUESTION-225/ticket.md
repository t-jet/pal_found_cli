---
id: QUESTION-225
type: question
title: Approve restricted reader provisioning or revise TESTEXEC-061 acceptance?
status: Closed
addressed_to: project-owner
created: 2026-12-04
updated: 2026-12-05
priority: High
assignee: project-owner
reporter: architect
time_spent_hours: 0.05
---

## Question
TESTEXEC-061 requires an independent reader confined to the assigned skill and task, with public retrieval and tool escapes denied. The v4 WSL jail passed 21 process canaries, but the available agent launcher has no proven per-reader allowlist for web/search/browser/MCP/outer exec. Which path do you authorize?

1. Provision a restricted reader orchestrator or service that exposes only the reviewed jailed host operation. DevOps and Tech Lead must supply the exact launcher/policy, bind reader identity and immutable packet, prove forbidden-tool calls fail and allowed host calls succeed, then obtain independent review before QA dispatch. Formal PASS remains pending until proven.
2. Approve a revised independent acceptance method with an explicit residual tool-isolation limit. BA and Architect must revise and obtain approval of the affected BA-DES-015/SA-DES-014 contracts and QA plan before dispatch. V4 evidence alone does not meet the existing contract.
3. Defer both. TESTEXEC-061 remains Blocked and formal semantic PASS pending.

Please select one path and name the accountable provisioning or design owner.

## Research Done
QUESTION-224 architect answer 20261204-170820-@architect; TESTEXEC-061 TL verdict 20261204-165806-@tech-lead and QA blocker 20261204-170110-@qa-engineer; indexed BA-DES-015 section 5 and SA-DES-014 verification-and-delivery sections 1-3 and gates G2/G5. No enforceable launcher or negative agent-tool canary has been demonstrated.

## Acceptance Criteria
- [ ] Project Owner selects one path and identifies accountable owner.
- [ ] If path 2, Project Owner states accepted residual isolation limit and required contract approval scope.
- [ ] QA and Tech Lead keep TESTEXEC-061 on hold until selected path is implemented and independently reviewed.
