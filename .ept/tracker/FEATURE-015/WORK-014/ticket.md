---
id: WORK-014
type: workitem
title: Draft A01 reader activity QA procedure amendment
status: In Progress
created: 2026-12-05
updated: 2026-12-05
priority: High
assignee: qa-engineer
reporter: qa-engineer
estimated_hours: 3
time_spent_hours: 1.5
---

# Draft A01 reader activity QA amendment

## Scope
Draft TESTEXEC-061 and TESTCASE-065 QA procedure text for QUESTION-246 option 2. Outer public-tool activity remains unobservable without trusted all-channel records; local-only reliance cannot be proven. Preserve frozen A01 v5 packet, host-process canaries, reader independence, exact candidate binding and semantic scoring. Reader dispatch and G2/G5 credit remain on hold until matched BA/SA/QA text passes independent review and separate Project Owner approval.

## Acceptance criteria
- Deliverable: isolated QA acceptance case and execution procedure amendment under .ept/docs/deliverables/qa/, aligned with BA WORK-012 and SA WORK-013.
- State OUTER_ACTIVITY_UNOBSERVED outcome, evidence limits, pre-dispatch and scoring checks, negative and recovery branches, and case-level PASS/FAIL/BLOCKED behavior.
- Preserve approved QUESTION-225 method as operative until separate owner approval; keep frozen prompts and expected decisions unchanged.
- Obtain BA, Architect and Tech Lead review and bind exact document hashes. No reader dispatch or formal G2/G5 PASS from draft authorization.

## Related documentation
BA-DES-015 section 5.1; SA-DES-014 verification-and-delivery section 3.2; TESTEXEC-061 20261205-105657 QA procedure; QUESTION-225 and QUESTION-246.
