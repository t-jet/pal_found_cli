---
id: WORK-017
type: workitem
title: Draft non-A01 reader QA acceptance procedure
status: Closed
created: 2026-12-11
updated: 2026-12-11
priority: High
assignee: qa-engineer
reporter: qa-engineer
estimated_hours: 6
time_spent_hours: 1.4
---

# Non-A01 reader QA procedure

## Scope

Draft case-specific QA method for TESTEXEC-061 beyond A01, TESTEXEC-063, TESTEXEC-072, TESTEXEC-083, BUG-SUB-107 and downstream TESTEXEC-064 under Q225 option 2. Q247 approval covers A01 only. Preserve current all-channel activity-record rule until separate owner approval after Q248. No reader dispatch, gate credit or remote publication.

## Acceptance criteria

- [ ] Deliverable: `.ept/docs/deliverables/qa/WORK-017-non-a01-reader-acceptance.md`, with exact packet and host-policy bindings, sibling/private open/list and network canaries, distinct reader/scorer/reviewer, case-specific semantic and negative controls, FAIL/BLOCKED predicates and proposed `OUTER_ACTIVITY_UNOBSERVED` residual.
- [ ] State G2/G5/G7 effect separately by packet; preserve A01 approved bytes and historical closed QA. Obtain independent Architect, BA and Tech Lead review and separate owner decision after Q248 before dispatch.
- [ ] Record isolated candidate commit, hashes, document-index integration handoff, review evidence and time. Draft grants no formal PASS.

## Related documentation

- `.ept/docs/deliverables/business_design/BA-DES-015-offline-development-knowledge.md`
- `.ept/docs/deliverables/architecture/SA-DES-014-offline-development-knowledge/verification-and-delivery.md`
- `.ept/docs/deliverables/qa/WORK-014-A01-reader-activity-procedure.md`
- FEATURE-015, QUESTION-225, QUESTION-247, WORK-015 and WORK-016 tracker decisions.
