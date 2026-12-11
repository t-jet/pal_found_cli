---
id: QUESTION-246
type: question
title: Choose A01 reader activity evidence route
status: Closed
addressed_to: project-owner
created: 2026-12-05
updated: 2026-12-11
priority: High
assignee: project-owner
reporter: architect
time_spent_hours: 0.05
---

## Question
TESTEXEC-061 A01 v5 passed host-process canaries, but current host exposes no trusted per-session inventory and native activity record across every outer shell/exec, web/search, browser and MCP/connector channel. Approved QUESTION-225 option 2 still requires those records. Which route do you authorize?

1. Retain the approved method. Provide or authorize a supported reader orchestrator/host with complete pre-dispatch inventory and native activity export, and name the accountable provisioning owner. DEVOPS-048 and TESTEXEC-061 stay blocked until exact session, packet and host-policy controls pass independent review and QA. This route preserves the approved evidence requirement.
2. Authorize BA, Architect and QA to draft a further acceptance amendment without the trusted all-channel record. Outer public-tool use would remain unobservable; the result could not prove that the reader relied only on local knowledge. This choice alone permits no dispatch or G2/G5 PASS. Revised BA/SA/QA wording, residual limit and fresh QA method require separate Project Owner approval before use.

## Research done
QUESTION-225 owner approval 20261205-152454 requires host-process guards and trusted activity. TESTEXEC-061 QA procedure 20261205-105657 requires a record for each available channel before dispatch. A01 v5 packet seal 88e410427c82a4c848e1943b19ed36e1929d6810112531e9ec46b5aea664e9b9 and host report 5f9b7f24cc9f4e5fa872341a15284f86ec937697d8c6eca27f75529948f9fc6d cover process controls. DEVOPS-048 diagnostic 20261205-155206 finds null launcher/record fields and no host export; codex exec --json uses a different session and policy. Architect answer QUESTION-245 20261205-155527 confirms no verified compliant provider in the current host.

## Acceptance criteria
- Owner selects one route and names accountable provisioning or amendment owner.
- A01 reader and G2/G5 remain HOLD until approved method is independently reviewed and QA verifies exact results.

## Related documentation
- BA-DES-015 section 5.1; SA-DES-014 verification-and-delivery section 3.2; TESTEXEC-061 comments 105657 and 154003.
