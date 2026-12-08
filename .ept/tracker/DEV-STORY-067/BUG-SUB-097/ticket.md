---
id: BUG-SUB-097
type: bug_subtask
title: Release candidate omits reviewed branch datasource restriction
status: Resolved
created: 2026-12-04
updated: 2026-12-04
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.08
---

# BUG-SUB-097: Release candidate omits reviewed branch datasource restriction

## Description

## Severity and affected version
High. Skills remote main 0377ced59e1155724a79771cecb1c4e17a73b22c and integration c82c4a4065007161a3340df8bd0df857acc73ce3. Static candidate-continuity failure, no tenant execution.

## Reproduction
Compare exact Git blob `.agents/skills/pal-found-dev/references/branching/integrations.md` on corrected BUG-SUB-065 commit 4e6824cd553821a3e256d34e7734f2de32cea80b versus both remote release refs. Corrected SHA-256 4b2e4f5c6ee5a4cfe25eaeef0b555c3fade1808617b1cf32dbf756818969d1bd; release refs SHA-256 65854e4e747403cc56833fb6d80e5aee80ffd0d0f17c789166e0e272ac19bead. Git merge-base 4e6824c and main is 2d65c9c; corrected commit is not ancestor of main. Search released guide for `direct datasource` and `dataset-backed`: neither exists.

## Expected
TESTCASE-072 T30-PB-01 and closed BUG-SUB-065 require local branch guide to state direct datasource outputs cannot be used on branches and give a supported dataset-backed path with access/verification boundary. Reviewed correction must be integrated into final candidate before TESTEXEC-072 can claim 12/12.

## Actual
Current remote integration/main omit both restriction and recovery. Prior one-case 6/6 PASS applies only to isolated corrected commit 4e6824c. Initial 55926d6 run was 11/12; current main changes eight owned branching/security/example paths, so eleven earlier decisions cannot be automatically carried forward.

## Fix and QA plan
Developer/release owner reconciles corrected guide with current main and audit metadata, preserves other candidate changes, obtains independent Tech Lead review, freezes new candidate. QA reruns all twelve cases with fresh blind reader, retains logs and per-case scores, and checks final candidate lineage. Keep historical BUG-SUB-065 Closed.

## Acceptance Criteria

- [ ] TODO: Define acceptance criteria

## Related Documentation

TODO: Add links to related documentation

## Notes

TODO: Add any additional notes
