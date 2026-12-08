---
id: BUG-SUB-068
type: bug_subtask
title: REST089 blind reader helper name rejected by private observation gate
status: Closed
created: 2026-12-01
updated: 2026-12-01
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.2
---

## Defect
Fresh independent reader authored 49 modules, 40 answer JSON files and one shared helper `_shared.py` using only the public `reader_prompts_v3.json` and frozen skill. Public prompt specifies no shared-helper filename. Reviewed `observe_results.py` hardcodes `_annex_support.py` in `validate_gate`; host also reads that name.

## Severity and affected version
High: formal TESTEXEC-083 observation cannot start. Windows PowerShell, Python 3.11.9, foundry-platform-sdk 1.101.0; reviewed flow SHA-256 `90933b70ca08ebc2cd63c7dc86c4228941c058e45ea1f9d3ca8bbeda89af8232`; frozen revision 7 SHA-256 `70f4ec4c1a32367bbe512ccb12f6a3a24d5fcaa76c9898db29ca2086300afa62`.

## Steps to reproduce
1. Read `.ept/tmp/rest089_exec083_stage_20261123/reader_only/reader_prompts_v3.json`; no helper filename is specified.
2. Read `.ept/tmp/rest089_exec083_fresh_reader_20261201/submissions/submission_metadata.json` (SHA-256 `7349f76fbfe61935c348e5c7d53249ad69c7c1ab822cdc355c7fd51664723fc6`): 90 submitted hashes include `_shared.py`, all current hashes match. Reader identity `/root/project_manager/fresh_reader_rest089_49`, UTC 2026-11-30T23:44:00.303619 to 23:52:38.139221.
3. Call `validate_gate` with that exact inventory and otherwise valid gate fields; exit 1, `AssertionError` at `assert set(bound) == supplied` (`observe_results.py:126`). No formal `collect` was run.

## Expected
One hash-bound shared helper chosen by blind reader is accepted, or an independently reviewed public contract names the required helper before reader authors files. Unlisted files remain denied.

## Actual
Private gate requires `_annex_support.py` despite public prompt omitting that name. Blind submission `_shared.py` is rejected before observation.

## Acceptance criteria
- Reviewed observation flow accepts the exact frozen 90-file reader inventory with one hash-bound helper, or a separately approved public prompt and fresh blind submission.
- Same-host controls reject unlisted files and unauthorized network use; hash mutation and extra helper negative controls fail closed.
- QA reruns preflight and formal collect without rewriting original reader files; each observation binds submission hash.
- TESTEXEC-083 records independent QA verification before BUG-SUB-068 closure.

## References
TESTEXEC-083 comment `20261201-015509-@qa-engineer`; BUG-SUB-035 historical correction; Question-203 current-host scope. No tenant effect claimed.
