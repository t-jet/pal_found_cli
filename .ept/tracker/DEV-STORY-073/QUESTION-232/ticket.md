---
id: QUESTION-232
type: question
title: Decide Resource.restore source conflict for REST073 ledger acceptance
status: Resolved
addressed_to: architect
created: 2026-12-04
updated: 2026-12-04
priority: High
assignee: architect
reporter: qa-engineer
time_spent_hours: 0.01
---

# QUESTION-232: Decide Resource.restore source conflict for REST073 ledger acceptance

## Description

## Question
Can `v2.filesystem.Resource.restore` be marked source-semantic accepted when local guidance explicitly states the SDK 1.101.0 conflict and requires authorized tenant verification, or is an authoritative API/source or approved tenant observation needed first? State the precise evidence and status the 48-row ledger promotion may use.

## Evidence
`maintainer/rest-domain-independent-review-073-current.json` marks this one operation UNCERTAIN: SDK docstring says active resource is ignored, while declared `ResourceNotDirectlyTrashed` conflicts. Checked `maintainer/rest-domain-authoring-register.json` has 47/48 REST073 semantic rows accepted and this row pending, with 48/48 independent QA rows pending. TESTEXEC-067 is Closed; independent v12 semantic reader result SHA-256 b6e743366b60d2ae24be1e442366d624b54cdbaedac2baa7af909353c04aea7e covers 493 rows and 2,958 dimensions on synthetic candidate 55926d6c752c3b69b7481946ca518991347f6028. Synthetic success does not prove live restore behavior.

## Decision needed
Specify whether explicit source uncertainty plus bounded recovery meets the REST source-fidelity gate for `Resource.restore`, and if so which exact reviewed document/manifest and candidate SHA binds that decision. Otherwise name authoritative evidence and owner before ledger status changes. Preserve TESTEXEC-067 history; no 425 publication claim.

## References
DEV-STORY-073 archive handoff comment 20261204-182242-@qa-engineer; DEV-STORY-093 integrated acceptance; indexed BA-DES-015 and SA-DES-014.

## Acceptance Criteria

- [ ] TODO: Define acceptance criteria

## Related Documentation

TODO: Add links to related documentation

## Notes

TODO: Add any additional notes
