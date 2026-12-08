---
id: BUG-SUB-099
type: bug_subtask
title: Release candidate omits three Branching example assets
status: Resolved
created: 2026-12-04
updated: 2026-12-04
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.1
---

# BUG-SUB-099: Release candidate omits three Branching example assets

## Description

## Severity and affected version
High. Exact skills candidate 00042818c81bcba951fbcaa4457a29ac91d1ec0f, descendant of main 0377ced59e1155724a79771cecb1c4e17a73b22c. No tenant action.

## Reproduction
Stage only tracked `.agents/skills/pal-found-dev` bytes from exact 0004281 via `git archive`; public stage has 4,373 files, twelve unchanged TESTCASE-072 prompts, packet manifest SHA-256 f5cf68b6c56f818f76c82cea318e65b8a561fa2f57d2acb3b7661053b132711e. Run `python -B .ept/tmp/testexec072_candidate_000428_dec4/run_preflight.py`. Exit 1; frozen report SHA-256 3ef52d3dc157f18960c665495fdd3754b576f364be5ccd0d7122230230b64bc5 records FileNotFoundError for staged `examples/branching/verify_fixture.py`. `git ls-tree -r --name-only 0004281 -- .agents/skills/pal-found-dev/examples/branching` returns no files. `git diff --name-status 55926d6..0004281` shows deleted assess.py, scenarios.json and verify_fixture.py.

## Expected
DEV-STORY-067, DEV-072 and UNITTEST-072 own source-exact Branching examples inside standalone skill. TESTEXEC-072 must run guarded local example checks and twelve semantic cases against one candidate.

## Actual
Current candidate lacks all three example assets, so reviewed operator preflight cannot execute local fixture. No reader launched; prior 55926d6 example evidence is historical and cannot be borrowed.

## Fix and QA plan
Developer identifies intended current branch fixture contract, restores or replaces the three owning-folder assets in a new immutable candidate, preserves BUG-SUB-097/098 guide correction, runs focused tests, and obtains independent Tech Lead review. QA re-stages exact tracked bytes, reruns guard preflight, then launches fresh twelve-case blind reader only after packet/host approval. No current-candidate PASS claim.

## Acceptance Criteria

- [ ] TODO: Define acceptance criteria

## Related Documentation

TODO: Add links to related documentation

## Notes

TODO: Add any additional notes
