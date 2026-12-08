---
id: BUG-SUB-071
type: bug_subtask
title: REST089 annex host denies frozen public reader paths
status: Closed
created: 2026-12-01
updated: 2026-12-01
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.05
---

## Defect
First formal TESTEXEC-083 collect denied A07, A08 and A09 reads of actual staged public reader. Revised annex host sets `READER=(ORIGINAL/reader).resolve()` while blind reader received `.ept/tmp/rest089_exec083_stage_20261123/reader_only/reader/`. Audit guard calls public staged catalog, Connection create page and LICENSE private files.

## Severity and affected version
High. Windows PowerShell, Python 3.11.9, foundry-platform-sdk 1.101.0; reviewed flow SHA-256 `3ad12037874e4a2cdd576684038c0bbcf6f3d4d2412e4a01782a1523f2d21bbe`; revision 7 SHA-256 `70f4ec4c1a32367bbe512ccb12f6a3a24d5fcaa76c9898db29ca2086300afa62`.

## Reproduction
Compare public packet location/hash in TESTEXEC-083 comment `20261201-014309-@qa-engineer` with revised `rest089_bug068_candidate/reader_host_v3.py` READER constant. Read formal `qa_observations_20261201.json` SHA-256 `2bf10959f33c6ef2a308600c2c74c3bedfdc5310f48bfc745753960470a15990`: A07, A08 and A09 have `PermissionError` and denied public paths. Independent Tech Lead classification: TESTEXEC-083 comment `20261201-022202`.

## Expected
Annex host permits exact hash-bound staged public reader files and denies unlisted/private paths, writes and network.

## Actual
Host allows a different reader directory and denies three legitimate public staged paths.

## Acceptance criteria
- Bind exact staged public reader tree path and approved file hashes to host allowance; deny private/unlisted paths, writes and network.
- Tech Lead independently reviews new exact flow hashes and current-host controls.
- QA retests A07-A09 and full annex scope separately, preserving first-run FAIL evidence and frozen reader bytes.

## References
TESTEXEC-083 comments `20261201-022025-@qa-engineer`, `20261201-022203-@qa-engineer`; Blocks LINK-02309. No tenant effect.
