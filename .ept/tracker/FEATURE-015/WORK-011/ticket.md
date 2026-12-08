---
id: WORK-011
type: workitem
title: Revise Resource.restore G7 architecture acceptance for limited variance
status: Closed
created: 2026-12-05
updated: 2026-12-05
priority: High
assignee: architect
reporter: architect
estimated_hours: 3
time_spent_hours: 2.5
---

# WORK-011: Revise Resource.restore G7 architecture acceptance for limited variance

## Scope
Propose SA-DES-014 G7/source-fidelity amendment for QUESTION-234 option 3, limited to SDK 1.101.0 v2.filesystem.Resource.restore active-resource (NOT_TRASHED) uncertainty. Preserve WORK-008 reader/source-method proposal as a distinct change, and align with BA WORK-010 and QA REST073 plan. No implementation, live tenant test, operation PASS or ledger promotion.

## Acceptance criteria
- Deliverable: revise SA-DES-014 verification-and-delivery G7 and any directly affected source section to define exact NOT_TRASHED variance, distinct DIRECTLY_TRASHED and ANCESTOR_TRASHED evidence, safe active-RID pre-read/recovery, current candidate/source binding, 48-row REST073 impact and fail-closed unresolved status.
- Update document index for changed SA meaning/status. Record independent BA, QA and Tech Lead review and obtain explicit Project Owner approval of the matched BA/SA/QA residual limit before limited G7 use.
- Preserve historical 47 source-accepted rows and TESTEXEC-067 synthetic 48-row result as scoped history. Require current-candidate guide/contract/example hash review and affected retest before formal acceptance. Record exact paths/hashes, dependency and time in comments.

## Dependencies
QUESTION-234 owner option 3 comment 20261205-105011; BA WORK-010 isolated proposal 695e6f2ac42bf71eba931f3d966a3b875a3fcc79 and corrected successor 2f60fa538581064602c25a613b5729fd57bb7d2b; WORK-008 separate option2/no-storage proposal 54ff441820c671e9655940dde72bbcb00c02f7b9; QUESTION-232, DEV-STORY-073, TESTEXEC-067, TESTCASE-065.

## Related documentation
.ept/docs/deliverables/architecture/SA-DES-014-offline-development-knowledge/verification-and-delivery.md; .ept/docs/deliverables/architecture/SA-DES-014-offline-development-knowledge/rest-and-sources.md; .ept/docs/deliverables/business_design/BA-DES-015-offline-development-knowledge.md; .ept/docs/document_index.md.
