---
id: BUG-SUB-070
type: bug_subtask
title: REST089 native reader harness passes resource client against root-client public contract
status: Closed
created: 2026-12-01
updated: 2026-12-01
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.05
---

## Defect
First formal TESTEXEC-083 collect produced 548/548 native technical FAIL with zero SDK requests. Public reader `client-behavior.md` presents root `FoundryClient`; prompt specifies `invoke(client, inputs, mode)` without resource-instance type. Frozen reader `_shared.py` follows `client.connectivity.Connection`, `client.streams` or `client.sql_queries`. Native host passes a resource client such as `ConnectionClient`; OP01 records `AttributeError: ConnectionClient has no attribute connectivity`.

## Severity and affected version
High. Windows PowerShell, Python 3.11.9, foundry-platform-sdk 1.101.0; reviewed flow SHA-256 `3ad12037874e4a2cdd576684038c0bbcf6f3d4d2412e4a01782a1523f2d21bbe`; revision 7 SHA-256 `70f4ec4c1a32367bbe512ccb12f6a3a24d5fcaa76c9898db29ca2086300afa62`.

## Reproduction
Read public `reader_only/reader/references/rest/client-behavior.md`, `reader_prompts_v3.json` OP01, fresh frozen `submissions/_shared.py`, and `rest089_bug068_candidate/native_reader_host_v3.py` run_sync/run_async. Read formal `qa_observations_20261201.json` SHA-256 `2bf10959f33c6ef2a308600c2c74c3bedfdc5310f48bfc745753960470a15990`: OP01 and 547 other native observations fail before request. Independent Tech Lead classification: TESTEXEC-083 comment `20261201-022202`.

## Expected
Harness supplies public root SDK client shape or independently approves and discloses a resource-instance contract before a blind reader authors submissions. Fixture calls reach mock transport under denied public network.

## Actual
Resource client lacks root namespace attribute; 548 native probes FAIL with zero requests.

## Acceptance criteria
- Align public client contract and actual host shape without editing frozen reader or private oracle.
- Tech Lead independently reviews new exact flow hashes, native route, denial controls and first-run evidence binding.
- QA retests current-host negatives and all 40 native cases; preserve first-run FAIL report and record new observations separately.

## References
TESTEXEC-083 comments `20261201-022025-@qa-engineer`, `20261201-022203-@qa-engineer`; Blocks LINK-02307. No tenant effect.
