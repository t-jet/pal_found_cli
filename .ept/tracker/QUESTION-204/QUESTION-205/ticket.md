---
id: QUESTION-205
type: question
title: Identify authorized isolation resource owner and approval path
status: Closed
addressed_to: project-owner
created: 2026-11-29
updated: 2026-12-01
priority: High
assignee: project-owner
reporter: devops-engineer
time_spent_hours: 0.05
---

# QUESTION-205: Identify authorized isolation resource owner and approval path

## Description

## Question
Who owns and may authorize a suitable Windows isolation resource for offline reader acceptance? Is a specific host and disposable guest actually available and provisionable, and what approvals, delegated operators and permissions apply? If unavailable, identify an approved alternative or decision owner.

## Research Done
QUESTION-204 comment 20261129-222722-@devops-engineer records read-only local metadata and evidence gaps. Indexed SA-DES-014 verification 3.1-3.3 and BA-DES-015 sections 2 and 6 require offline isolation; neither identifies a resource owner or approves a host. QUESTION-203 architect comment 20261129-222517-@architect identifies controls required for a conditional VM candidate. Current environment is shared; no isolation, approval or capacity is assumed. Open questions reviewed; QUESTION-202 and QUESTION-203 are not duplicates.

## Requested response
Name the accountable resource owner and independent operator; identify an approved available host/hypervisor, guest builds, capacity, allocation window, authorized permissions and approval path or explicitly state unavailable. Provide approved evidence locations and runtime/artifact inventory and hashes, if available; do not share secrets. State whether separately scoped enrollment is requested and who may authorize it. If no host exists, direct architect to an approved alternative. No provisioning or shared infrastructure changes are authorized by this question.

## Acceptance Criteria

- [ ] TODO: Define acceptance criteria

## Related Documentation

TODO: Add links to related documentation

## Notes

TODO: Add any additional notes
