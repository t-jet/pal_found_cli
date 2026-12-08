---
id: QUESTION-234
type: question
title: Choose source-resolution route for Resource.restore
status: In Progress
addressed_to: project-owner
created: 2026-12-04
updated: 2026-12-04
priority: High
assignee: project-owner
reporter: architect
---

## Question

Pinned SDK 1.101.0 and current official Restore Resource page both say an untrashed resource is ignored and declare ResourceNotDirectlyTrashed. Exact active-resource behavior remains unresolved. Which evidence route do you authorize before G7 source-fidelity acceptance?

1. Recommended: request a version-bound clarification from the API provider covering NOT_TRASHED, DIRECTLY_TRASHED and ANCESTOR_TRASHED outcomes. No live mutation occurs while waiting.
2. Authorize QA to run a controlled tenant test on owner-approved disposable resources in all three states, with before/after RID and trash-status reads, response/error, identity, enrollment/version, time and independent review. Name tenant owner and constraints.
3. Approve a stated G7 variance that permits an unresolved active-resource branch, after BA and Architect revise acceptance contract and QA records residual limit. This changes previously approved acceptance and requires explicit scope.

Choice authorizes only selected evidence/design route. It does not mark operation accepted or authorize ledger promotion.

## Research Done

Searched open Resource.restore and tenant-restore questions; QUESTION-232 is source-fidelity ruling, not owner authorization. QUESTION-225 concerns reader isolation and QUESTION-228 source-page retention, so neither answers this question. Reviewed indexed BA-DES-015 and SA-DES-014 sections 2.2, 2.3 and G7, DEV-STORY-073 and TESTEXEC-067 comments, pinned SDK resource.py lines 598-608 and current official Restore Resource page. QUESTION-232 architect comment 20261204-182804 holds source-semantic UNCERTAIN; TESTEXEC-067 fixture PASS cannot determine live behavior.

## Acceptance criteria

- [ ] Project Owner selects one route and names accountable provider-contact, tenant or design owner.
- [ ] QA and independent source reviewer bind resulting evidence to SDK 1.101.0 and exact immutable skills candidate.
- [ ] DEV-STORY-073 remains blocked and G7 pending until evidence and affected guidance pass review.

## Related documentation

- `.ept/docs/deliverables/architecture/SA-DES-014-offline-development-knowledge/rest-and-sources.md` sections 2.2-2.3.
- `.ept/docs/deliverables/architecture/SA-DES-014-offline-development-knowledge/verification-and-delivery.md` G7.
- https://www.palantir.com/docs/foundry/api/filesystem-v2-resources/resources/restore-resource
