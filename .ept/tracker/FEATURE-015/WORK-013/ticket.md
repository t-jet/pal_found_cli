---
id: WORK-013
type: workitem
title: Draft A01 reader activity architecture amendment after owner option 2
status: In Progress
created: 2026-12-05
updated: 2026-12-05
priority: High
assignee: architect
reporter: architect
estimated_hours: 4
time_spent_hours: 1.6
---

# WORK-013: Draft A01 reader activity architecture amendment after owner option 2

## Scope
Draft SA-DES-014 verification and G2/G5 amendment after QUESTION-246 owner option 2. Current host has no trusted all-channel activity export. State that outer public-tool use remains unobservable and local-only reliance cannot be proven. Preserve frozen A01 v5 process canaries and prior QUESTION-225 approval as historical. No reader dispatch, G2/G5 PASS, implementation, or publication.

## Acceptance criteria
- Deliverable: revise SA-DES-014 verification-and-delivery with precise pre-dispatch packet, fresh-reader, process host, scorer and residual-exposure controls under the proposed amendment. Define outcome and failure labels without claiming outer-tool non-use.
- Align BA WORK-012 and QA TESTEXEC-061/TESTCASE-065 method. Update document_index after BA-only integration. Bind Q246 choice, Q245/DEVOPS048 dependency, technical limits and migration steps.
- Obtain BA, QA and Tech Lead independent review and separate Project Owner approval of exact BA/SA/QA packet before any reader dispatch or G2/G5 verdict. Record hashes, affected tickets and time.

## Related documentation
BA-DES-015 section 5.1; SA-DES-014 verification-and-delivery section 3.2 and G2/G5; QUESTION-225, QUESTION-245, QUESTION-246; TESTEXEC-061 and TESTCASE-065.
