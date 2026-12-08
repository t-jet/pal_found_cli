---
id: QUESTION-237
type: question
title: Authorize evidence-only production QA topic PR before G1-G7?
status: Closed
addressed_to: project-owner
created: 2026-12-04
updated: 2026-12-05
priority: High
assignee: project-owner
reporter: devops-engineer
time_spent_hours: 0.05
---

# QUESTION-237: Authorize evidence-only production QA topic PR before G1-G7?

## Description

## Question

DEVOPS-047 authorizes final skills publication only after independent G1-G7 acceptance. Those gates remain open. May DevOps push exact local evidence-only skills commit d6ecb6cbaf8470316c4b2644692294b0df6a6bef as a new topic branch and open a PR against skills main 0377ced59e1155724a79771cecb1c4e17a73b22c for GitHub validation and independent review? Approval would cover topic push and PR creation only. It would not authorize merge, parent gitlink update, G8 claim, or final FEATURE-015 release.

## Research Done

Read indexed SA-DES-014 verification-and-delivery, WORK-007 release-pin plan, DEVOPS-047, TESTEXEC-073, and exact QA/TL archive comments 20261204-183222-@qa-engineer and 20261204-183712-@tech-lead. QA original archive commit 70494ee90177664b23a6565a7498dc6c1eae2778 has parent cee3d98; isolated d6ecb6c cherry-picks it onto remote skills main 0377ced. All 66 added paths and Git blob IDs match exactly, archive manifest SHA-256 7bd105e482250e3a1788a8b08f0776c9c5e69609858d25fb29d9df3d7f096ac1, no distributed skill/source changes, clean worktree, CRLF-aware diff check pass, four focused tests pass. Remote main remains 0377ced; parent main c110efe still pins cee3d98. No push or PR occurred. Prior QUESTION-206 approved only a different scoped metadata push/PR and does not answer this evidence commit.

## Acceptance criteria

- [ ] Project Owner expressly allows or declines topic push and PR creation for exact d6ecb6c evidence-only scope.
- [ ] Independent GitHub review and merge remain separate decisions.
- [ ] QA TESTEXEC-073 keeps In Progress until retained bytes are published and read back at exact remote SHA; DEVOPS-047 final G1-G7/G8 conditions remain intact.

## Related documentation

- .ept/docs/deliverables/architecture/SA-DES-014-offline-development-knowledge/verification-and-delivery.md section 3.4.
- .ept/docs/deliverables/qa/WORK-007-release-pin-plan.md.

## Acceptance Criteria

- [ ] TODO: Define acceptance criteria

## Related Documentation

TODO: Add links to related documentation

## Notes

TODO: Add any additional notes
