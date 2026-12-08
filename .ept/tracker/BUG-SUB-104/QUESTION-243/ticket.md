---
id: QUESTION-243
type: question
title: Authorize scoped Ruff correction topic push and PR?
status: Closed
addressed_to: project-owner
created: 2026-12-05
updated: 2026-12-05
priority: High
assignee: project-owner
reporter: qa-engineer
time_spent_hours: 0.05
---

# QUESTION-243: Authorize scoped Ruff correction topic push and PR?

## Description

## Question
May DevOps push exact local skills commit d9eb94ebe250fe2440d7b925c6865bee1d8ed945 as a new topic branch and open a PR against skills main bb6bbf5d546d7fe6093e5c3e7f48573f931b94cc for GitHub validation and independent review? Approval would cover topic push and PR creation only. It would not authorize merge, parent gitlink update, G8, or final FEATURE-015 release.

## Research Done
Post-merge run 47501418894 failed 14 Ruff F821 diagnostics in two frozen production reader outputs. BUG-SUB-104 tracks the fix. Candidate d9eb94e changes only pyproject.toml: exact P04 and V5 archived reader paths ignore F821. Independent Tech Lead comment 20261205-110604 and QA comment 20261205-110734 give scoped local PASS. QA report SHA-256 17b80fb7ba3f10fe23046193d0850e36a9d681cd76d30ab2c9e66e2e08f92fc9: baseline Ruff exit 1 with 14 errors, candidate exit 0, unrelated and adjacent F821 remain enforced, F401 remains enforced, three production tests pass. All 66 archived Git blobs and manifest remain byte-identical to merged main; prior remote readback report SHA-256 d0d77744c2e3d1a3aaef239eb57224e1b679364f46fe81a9992e0ca561f3f01f. QUESTION-237 authorized only earlier d6ecb6c evidence PR and is Closed. TESTEXEC-073 remains In Progress.

## Acceptance criteria
- Project Owner expressly allows or declines topic push and PR creation for exact d9eb94e scope.
- GitHub independent review, merge, post-merge exact-main CI, parent pin and release remain separate.
- BUG-SUB-104 and TESTEXEC-073 remain held until approved workflow and validation finish.

## Related documentation
Indexed SA-DES-014 verification-and-delivery section 3.4; WORK-007 release-pin plan; TESTEXEC-073; DEVOPS-047.
