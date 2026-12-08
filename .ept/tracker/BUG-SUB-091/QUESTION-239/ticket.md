---
id: QUESTION-239
type: question
title: REST089 A08 541 source symbols versus 381 reader-linked definitions
status: Closed
addressed_to: architect
created: 2026-12-04
updated: 2026-12-04
priority: High
assignee: architect
reporter: qa-engineer
time_spent_hours: 0.4
---

# QUESTION-239: REST089 A08 541 source symbols versus 381 reader-linked definitions

## Description

# Question
Public reader_prompts_v3.json SHA-256 83ebc743e79e015c61391f145922e83e7859f2a1ff95b3779e982ebe94e47ad2 gives A08 independent frozen-source closure of 541 definitions, without numeric cap. FEATURE-015-rest-operation-partitions.json DEV-STORY-089 says initial_transitive_symbol_count 541. Frozen v9/v10 reader trace returns 237 model plus 144 error definitions, 381. QA followed all local Markdown model links from the 40 staged operation contracts transitively and reached the same 381 existing definition pages; no additional linked local definitions surfaced.
## Decision requested
Does 541 mean an exact unique-source symbol set that standalone reader must be able to discover from public links? If yes, identify frozen source set/version and required public authoring/link remediation. If 541 is only an initial estimate or counts a different unit, specify correct public task and private scoring contract to version before any reader rerun. No invented links or private oracle disclosure.
## Evidence
Staged reader: .ept/tmp/rest089_exec083_stage_20261123/reader_only/reader; v9 trace: .ept/tmp/rest089_host_v9_a09/reader_assessor_runtime/REST089-A08.observed.json; TESTEXEC-083 and BUG-SUB-091. Formal acceptance remains false.

## Acceptance Criteria

- [ ] TODO: Define acceptance criteria

## Related Documentation

TODO: Add links to related documentation

## Notes

TODO: Add any additional notes
