---
id: WORK-008
type: workitem
title: Revise offline reader isolation architecture after owner option 2
status: Closed
created: 2026-12-04
updated: 2026-12-05
priority: High
assignee: architect
reporter: architect
estimated_hours: 5
time_spent_hours: 2.25
---

# WORK-008: Revise offline reader isolation architecture after owner option 2

## Description
Amend indexed SA-DES-014 verification contract for QUESTION-225 owner option 2 and QUESTION-228 no-storage decision. Preserve revision 2 approvals and v4 host/process preflight as historical. Architecture and acceptance design only; no QA dispatch, source PASS or publication claim.

## Acceptance criteria
- Revise SA-DES-014 verification-and-delivery sections 3.1-3.3 and G2/G5/G7 with the exact observed-offline reader method, residual outer agent-tool exposure, complete trusted activity/inventory requirements, per-case process canaries, packet and identity bindings, failure labels, and independent semantic scoring.
- Revise SA-DES-014 G2/G7 source method to match BA-DES-015 proposed section 5.2: transient official full-body retrieval in .ept/tmp, independent same-byte claim review, representation-specific SHA-256 manifest, no raw page retention, drift/missing-source handling, and explicit historical non-replay limit.
- Update .ept/docs/document_index.md if document meaning or status changes. Align with BA WORK-009 and QA TESTEXEC-061/TESTCASE-065 through tracked review. Obtain BA and Tech Lead peer review, QA procedure alignment and explicit Project Owner approval of exact residual isolation and no-storage source contract before reader dispatch or source verdict promotion.
- Record affected tickets, source/packet identity, migration steps and evidence in comments; report time. Estimated total 5 hours, below eight-hour split threshold.

## Related documentation
QUESTION-225 owner answer 20261204-172909-@project-manager; QUESTION-228 owner answer 20261204-173353-@project-manager; QUESTION-202 Tech Lead ruling 20261204-173645-@tech-lead; QUESTION-229 manager interpretation 20261205-104740-@project-manager; SA-DES-014 verification-and-delivery; BA-DES-015 proposed WORK-009 amendment; FEATURE-015; TESTEXEC-061; TESTCASE-065.
