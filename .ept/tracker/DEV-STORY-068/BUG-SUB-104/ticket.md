---
id: BUG-SUB-104
type: bug_subtask
title: Archived production reader evidence fails Ruff F821 on merged main
status: In Progress
created: 2026-12-05
updated: 2026-12-05
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.25
---

# BUG-SUB-104: Frozen production reader evidence triggers Ruff F821

## Defect
Merged skills main `bb6bbf5d546d7fe6093e5c3e7f48573f931b94cc` includes reviewed TESTEXEC-073 evidence archive. GitHub Actions push run `47501418894`, job `145616079638`, fails `ruff check tests` with 14 F821 undefined-name diagnostics across two exact frozen files: five in `tests/fixtures/feature015_qa/evidence/testexec073_production/exact_main_0377ced/p04/reader_output/reader_p04.py`, nine in `tests/fixtures/feature015_qa/evidence/testexec073_production/exact_main_0377ced/v5/reader_output/reader.py`. These snippets use host-provided names and are retained reader output evidence.

## Reproduce
At exact merged commit `bb6bbf5`, run `python -m ruff check tests`. Exit 1, 14 F821. Downloaded CI log `.ept/tmp/testexec073_ci_47501418894_job.log` SHA-256 `077193d5f2f1848451649fcfad68267f15b9172f430ca95ee18d217408af94c1`.

## Expected
Reviewed QA archive and its manifest remain byte-identical. CI validation passes while F821 remains active for executable test code and unrelated paths. Any archive-byte edit requires fresh QA and Tech Lead review.

## Actual
Ruff treats frozen reader-output snippets as standalone Python modules and reports undefined host-provided names. Archive byte-integrity review separately passed; `.ept/tmp/testexec073_remote_readback_dec5.json` SHA-256 `d0d77744c2e3d1a3aaef239eb57224e1b679364f46fe81a9992e0ca561f3f01f`.

## Acceptance criteria
- Fix CI with narrow validation scope, preserve both frozen reader-output files and archive manifest, or obtain fresh independent byte review.
- Prove F821 still fails on unrelated test code.
- QA verifies exact error set clears and new exact-main CI. Tech Lead independently reviews fix; TESTEXEC-073 retains scoped verdict until then.
