---
id: BUG-SUB-093
type: bug_subtask
title: P06 QA reader packet omits production investigation evidence request
status: Closed
created: 2026-12-04
updated: 2026-12-04
priority: High
assignee: python-developer
reporter: qa-engineer
component: qa-fixture
time_spent_hours: 0.008
---

# BUG-SUB-093: P06 QA reader packet omits production investigation evidence request

## Description

# P06 reader packet defect

## Observed
Public TESTEXEC-073 packet v1 SHA-256 bd85e8487b9ffed97353e9e6b85e9a5f8d912622fd3567ae30f2b514fa5554a9 asks only for generic access handling, local route and evidence. Fresh blind reader answer for synthetic 403/200 covers REST authorization but omits production RID, branch/fallback, build/job, source/input/output transaction, check evaluation and consumer evidence.

## Expected
Approved TESTCASE-073 P06 comment 20261128-025758 requires the reader to name RID, branch, build, transaction and check evidence, while keeping local investigation usable with public DNS denied and separating fixture from live tenant.

## Reproduce
At exact skills main 0377ced59e1155724a79771cecb1c4e17a73b22c, inspect `.ept/tmp/testexec073_p01p03_p05p06_exactmain_v1/reader_packet.json`, then frozen `reader_output/P06-403.answer.json` and `P06-200.answer.json`. Each guarded command exited 0 with DNS/socket/HTTP denied once, mock response once, outbound zero; semantic output lacks the named production evidence. Packet wording is the immediate QA setup cause; no skill-content defect is established.

## Scope and severity
High priority QA acceptance blocker. Preserve v1 outputs; create corrected public packet v2 with explicit evidence categories, independent pre-reader review and fresh blind replay before TESTEXEC-073 sign-off. No live tenant claim.

## Acceptance Criteria

- [ ] TODO: Define acceptance criteria

## Related Documentation

TODO: Add links to related documentation

## Notes

TODO: Add any additional notes
