---
id: BUG-SUB-122
type: bug_subtask
title: Branching guide omits group-only review rejection rule
status: Closed
created: 2026-12-12
updated: 2026-12-12
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.4
---

## Severity and affected version
High. Skills candidate `7c9661f71590b78d433cb1dacc0d96c55d7f0717`; distributed `references/branching/git.md` SHA-256 `cec934138207ea7dff48c2ebb4e61e4fe7b1c07c2d325924de83541d9bf5d3f0`.

## Steps to reproduce
1. Read approved TESTCASE-072 T27 prompt `20261130-130528-@qa-engineer` and private R anchor `20261130-130538-@qa-engineer`.
2. Search the exact candidate distributed skill for no-rejections, rejected review, group approval and group review semantics.
3. Read `references/branching/git.md` lines 39-47: it covers an illustrative configured no-rejections block, but no group-only counterfactual.
4. Compare TESTEXEC-072 Architect source review `20261212-164848-@architect`: official branch-settings transient HTTP 200 response SHA-256 `90e4272540601ca5f989182de5934b5e5f9a16cdbc59d62d68e8336d762886d5`.

## Expected
The local guide distinguishes configured Require no rejections from group approval alone: another group member approval can supersede a rejection when no-rejections is absent. Required reviewer access and any separately configured policy still need checking. Preserve the existing no-rejections example.

## Actual
The distributed guide states only the no-rejections example. Full-skill search finds no group-only rule. T27 asks the reader for that rule, leaving local Palantir-specific guidance incomplete. T27 packet and reader held; no live merge or score.

## Acceptance criteria
- Developer adds a narrow source-backed conditional rule to the owning guide without weakening configured no-rejections.
- QA verifies exact corrected bytes, source meaning, local links and T27 task/rubric alignment; independent Tech Lead or Architect reviews the same candidate.
- QA freezes a versioned T27 public/private packet on corrected candidate before a fresh role-neutral reader. Preserve T26 and v9 answers/scores.

## References
TESTEXEC-072 `20261212-164725-@qa-engineer` and `20261212-164848-@architect`; TESTCASE-072 `20261130-105803-@qa-engineer`, `20261130-130528-@qa-engineer`; WORK-019.
