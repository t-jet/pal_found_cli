---
id: WORK-027
type: workitem
title: Define 068 scoped pilot business release acceptance
status: Closed
created: 2026-12-16
updated: 2026-12-16
priority: High
assignee: ba
reporter: ba
estimated_hours: 2
time_spent_hours: 1.5
---

# WORK-027: Define 068 scoped pilot business release acceptance

## Scope
Amend BA-DES-015 for owner-approved DEV-STORY-068 dedicated-ref release only.

## Acceptance criteria
- Given exact 068 assets and reviewed source and QA evidence, when dedicated ref is prepared, then only 068 receives scoped release credit after full unchanged CI and immutable SHA readback.
- Given parent pin PR, when user merges, then exact released SHA and rollback target are verified.
- Given other FEATURE-015 work pending, when 068 pilot completes, then other G1-G7 credit remains pending.

## Deliverables
BA-DES-015 scoped amendment and document index entry, independently reviewed.

## Related documentation
BA-DES-015 section 4 BD-015-12 and section 8; SA-DES-014 release; FEATURE-015 owner comment 20261216-144829; DEVOPS-047 20261216-144836.
