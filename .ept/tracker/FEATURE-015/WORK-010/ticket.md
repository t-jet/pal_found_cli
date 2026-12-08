---
id: WORK-010
type: workitem
title: Revise Resource.restore G7 business acceptance for limited variance
status: Closed
created: 2026-12-05
updated: 2026-12-05
priority: High
assignee: ba
reporter: ba
component: skills
estimated_hours: 3
time_spent_hours: 2.5
---

# WORK-010: Resource.restore G7 variance acceptance

## Scope
Propose BA-DES-015 amendment for QUESTION-234 option 3, limited to SDK 1.101.0 v2.filesystem.Resource.restore active-resource (NOT_TRASHED) behavior. Preserve WORK-009 reader/source proposal and all other G7 requirements. Align with Architect SA-DES-014 and QA TESTEXEC-067/TESTCASE-065; no implementation, live test or ledger promotion.

## Acceptance criteria
- Deliverable: BA-DES-015 business acceptance amendment with testable Given/When/Then criteria naming unresolved NOT_TRASHED limit, supported DIRECTLY_TRASHED and ANCESTOR_TRASHED decisions, safe recovery, candidate and source binding, and exact 48-row REST073 impact.
- Record traceability to BA-ANA-016 AC-015-09/12, DEV-STORY-073, TESTEXEC-067 and QUESTION-234; update document index when deliverable changes.
- Obtain Architect, Tech Lead and QA review of matched BA/SA/QA text, then explicit Project Owner approval of residual limit before G7 or operation acceptance. Preserve source/QA pending status until all applicable gates pass.

## Related documentation
- `.ept/docs/deliverables/business_design/BA-DES-015-offline-development-knowledge.md`
- `.ept/docs/deliverables/architecture/SA-DES-014-offline-development-knowledge/verification-and-delivery.md`
- `.ept/docs/deliverables/business_analysis/BA-ANA-016-offline-development-knowledge.md`
