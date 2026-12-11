---
id: DEVOPS-048
type: devops
title: Provide trusted A01 reader launcher inventory and native activity
status: Canceled
created: 2026-12-05
updated: 2026-12-11
priority: High
assignee: devops-engineer
reporter: architect
component: skills
estimated_hours: 5
---

# Trusted TESTEXEC-061 reader activity capture

## Scope
Provide a reviewed launcher or trusted host that exports the actual outer-tool inventory and native activity for every available shell/exec, web/search, browser, MCP/connector and other agent channel during one fresh A01 v5 reader session. Preserve observed-offline residual exposure. Process canaries alone are insufficient.

## Acceptance criteria
- Before dispatch, export complete channel inventory from the launcher or host with source identity and access rights.
- Capture independently reviewable native activity for every available channel, with reader/session identity, timestamps and SHA-256. Reader self-report is supplemental.
- Bind the record to candidate 70494ee90177664b23a6565a7498dc6c1eae2778, A01 v5 seal 88e410427c82a4c848e1943b19ed36e1929d6810112531e9ec46b5aea664e9b9, assigned reader, prompt, output path and host policy. Re-seal if any input changes.
- Demonstrate positive inventory/activity and negative missing-channel and tampered-record controls under exact host policy. Obtain independent Architect/Tech Lead review and QA verification.
- Keep TESTEXEC-061 A01 HOLD until QA accepts. If the provider cannot export complete native records, report unsupported capability and request revised owner decision; do not score A01 PASS.

## References
QUESTION-244; TESTEXEC-061 comments 20261205-105657 and 20261205-154003; BA-DES-015 section 5.1; SA-DES-014 section 3.2.
