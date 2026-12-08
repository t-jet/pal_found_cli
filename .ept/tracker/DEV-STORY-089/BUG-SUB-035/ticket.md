---
id: BUG-SUB-035
type: bug_subtask
title: REST089 formal reader gate prevents observations and rejects valid submission dependencies
status: Closed
created: 2026-11-24
updated: 2026-12-01
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.015
---

## Defect

TESTEXEC-083 cannot run 49 frozen reader submissions through the approved revision 7 interface. Environment is Windows PowerShell, Python 3.11.9, foundry-platform-sdk 1.101.0. Approved case manifest SHA-256 is 70f4ec4c1a32367bbe512ccb12f6a3a24d5fcaa76c9898db29ca2086300afa62.

## Reproduction

Read approved `execute_candidate_revision7.py` reader dispatch and `full_runner_v3.py` lines 397-430. Compare `reader_host_v3.py` read allowance with `REST089-A01.py` import of `_annex_support.py`. Inspect `reader_submissions_inventory_20261123.json` for 40 bare-heading schema mismatches. TESTEXEC-083 comment 20261124-111443-@qa-engineer records paths and evidence.

## Expected

Frozen submissions run under offline controls to produce immutable observations. Independent reviewer then scores all 294 dimensions. Final aggregation validates evidence.

## Actual

Runner requires semantic PASS before observation. Annex host denies shared helper. Written-answer validator requires a path-qualified heading absent from public answer schema. Formal reader cases remain unexecuted.

## Acceptance criteria

- A reviewed observation entrypoint binds approved manifest and submissions before execution.
- Annex host permits only hash-bound shared helper and rejects unlisted files.
- Answer schema and validator agree while preserving frozen reader meaning.
- Final aggregation rejects missing and failed dimensions. Negative controls pass.
- Original approved case package and reader bytes remain traceable.
