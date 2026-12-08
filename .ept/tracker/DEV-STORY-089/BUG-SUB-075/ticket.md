---
id: BUG-SUB-075
type: bug_subtask
title: REST089 v3 collector rejects new reader metadata identity
status: Closed
created: 2026-12-01
updated: 2026-12-04
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.23
---

# BUG-SUB-075: REST089 v3 collector rejects new reader metadata identity

## Defect
Reviewed host flow SHA-256 7b8f76bc95a15c28e606e8462589d2adfbf15cbe6bb9d0a8042197c1be8d3b65 hardcodes v1 reader metadata SHA-256 7349f76fbfe61935c348e5c7d53249ad69c7c1ab822cdc355c7fd51664723fc6 in .ept/tmp/rest089_bug073_074_candidate_v3/observe_results.py line 19. validate_gate lines 142-143 requires both gate metadata SHA and submission metadata SHA to equal the v1 value. Approved v3 public prompt requires a new versioned reader submission, which cannot pass this gate.

## Severity and affected version
High TESTEXEC-083 execution blocker. Windows PowerShell, Python 3.11.9, foundry-platform-sdk 1.101.0; flow SHA-256 7b8f76bc95a15c28e606e8462589d2adfbf15cbe6bb9d0a8042197c1be8d3b65; public prompt SHA-256 83441e29607e1eaa57e272f2f046ee37df399f80349cbaaf479c6c63a5a90b40.

## Reproduction
Run rg -n READER_METADATA_SHA .ept/tmp/rest089_bug073_074_candidate_v3/observe_results.py. Lines 19 and 142-143 show the v1 constant and equality assertions. Frozen v2 metadata SHA-256 3079e3c09a20bc40f95522b512281fc1d746af175c9e46757e73fdc61b64dad1 already differs. V3 freeze pending. No formal v3 collect attempted.

## Expected
Collector accepts exactly the frozen v3 metadata SHA and its 90 inventoried file hashes after QA freeze, preserving identity checks. An independently reviewed version selector bound to approved metadata is also acceptable.

## Actual
Current collector only accepts v1 metadata SHA. Correct v3 metadata will fail at validate_gate before observation. Old metadata must not be copied or faked.

## Acceptance criteria
- Developer owns versioned runner correction after v3 reader freeze; reader bytes remain unchanged.
- Bind exact v3 metadata SHA and 90-file inventory, identity and public reader tree; preserve v1/v2 reports.
- Independent Tech Lead reviews exact new flow hash and controls including wrong metadata and changed file rejection.
- QA verifies preflight and controls, then formal 49-case collect under reviewed denial controls.

## Reference
TESTEXEC-083 comment 20261201-031804-@qa-engineer defines approved public v3 handoff. No tenant effect.
