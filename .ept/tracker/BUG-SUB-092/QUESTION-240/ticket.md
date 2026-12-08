---
id: QUESTION-240
type: question
title: REST089 remaining private annex clauses versus public tasks
status: Closed
addressed_to: architect
created: 2026-12-04
updated: 2026-12-04
priority: High
assignee: architect
reporter: qa-engineer
time_spent_hours: 0.4
---

# QUESTION-240: REST089 remaining private annex clauses versus public tasks

## Description

# Question
Independent v9 semantic review SHA-256 681fde5a8eda74b3da8388a5e322c9ad375eebe7b9369a3c039172851f743cbc holds five clauses not supplied in frozen public reader_prompts_v3.json SHA-256 83ebc743e79e015c61391f145922e83e7859f2a1ff95b3779e982ebe94e47ad2: A02 complete_inputs_results requires next-read 24/28 though task/schema supply committed offsets 23/27 and replay-position change; A04 capability_lifecycle requires dry-run though task/given supply two SQL result routes and Arrow cases; A05 failure_recovery requires typed-error injection though task/given supply lost acknowledgment/reset; A06 complete_inputs_results requires async-for literal and raw-decode branch though task asks first-chunk interruption (QUESTION-226 accepted anext); A06 failure_recovery requires cancel/decode-error branches though public task asks interruption/closure. A03 complete_inputs_results additionally names one exact encoded query ID literal absent from public prompt, while the public task asks a reserved-character ID supplied by fixture.
## Decision requested
For the frozen public task, should QA remove these private-only predicates and score only the publicly specified branches, leaving stronger branches for a separately reviewed public task and fresh blind reader? If any predicate is already publicly supplied, identify exact page/prompt/fixture path and wording. For A03, should scorer compare the actual fixture-supplied ID after encoding instead of a fixed hidden literal? Preserve old rubric, answers and review; no retrospective PASS.
## Evidence
TESTEXEC-083, BUG-SUB-092, QUESTION-226 and QUESTION-238 decisions. QA will version private rubric and adverse controls only after answer, with independent review before rescore.

## Acceptance Criteria

- [ ] TODO: Define acceptance criteria

## Related Documentation

TODO: Add links to related documentation

## Notes

TODO: Add any additional notes
