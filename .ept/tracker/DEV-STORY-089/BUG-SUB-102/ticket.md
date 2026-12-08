---
id: BUG-SUB-102
type: bug_subtask
title: REST089 v14 A09 comparator rejects corrected definition leaves
status: Closed
created: 2026-12-04
updated: 2026-12-04
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.0067
---

# REST089 v14 A09 comparator rejects definition leaves

## Severity and version
High. Frozen v14 reader metadata SHA-256 bad266712fb4b3dc4a903b10550d9805a08eb5d4d02050e5db41c177ac82927b on old 4,371-file public stage; host flow SHA-256 0dfda8daafa85b462e153836147d971500f3f4742b0915d1210ccafc774d0adf.

## Reproduce
Run guarded collect command in TESTEXEC-083 comment 20261204-223303-@qa-engineer. Read `.ept/tmp/rest089_host_v14_collect/reader_assessor_runtime/REST089-A09.observed.json` SHA-256 782d1e34e43fea6d474e069cfe537da76897788cde81b1555804a8318ab8f821. Compare `outcome.value.observations.resource_leaves` with `full_runner_v3.py::validate_annex_semantic_observations`.

## Expected versus actual
Public A09 and BUG-SUB-101/Q238 require definition leaves. V14 returns 3,689 definition leaves, excluding 31 Python examples and 12 guides previously misclassified. Host comparator still includes all paths containing `/contracts/` or `/models/`; it expects those 43 non-definition paths. A09 technical verdict FAIL, `approved comparator rejected observation`. Top-level public keys match. Expected reviewed comparator to evaluate definition leaves while preserving links, attribution and guard checks.

## Acceptance criteria
- Tech Lead confirms public A09 leaf scope and exact 43-path mismatch before host change.
- Versioned comparator, gate and flow bind frozen public stage and reviewed reader submission.
- Fresh guarded A09 adverse and 49-case/557-probe retest, exact identity/hash audit and independent technical review precede semantic review.

## Evidence and links
TESTEXEC-083 observation manifest `.ept/tmp/rest089_host_v14_collect/qa_observations_v14.json` SHA-256 9be9adbd5ee29abc6ae185c5987eb5f040017aeccc1be3709e1b07317aa6df45; QA audit `.ept/tmp/rest089_exec083_v14_qa_audit/qa_technical_audit_v14.json` SHA-256 e838485b329e009a8e6517cb32f90465bfa875a9b6dbeade7de4c78fb7db97d0. Contains LINK-02432, RelatesTo LINK-02433, Blocks LINK-02434. No tenant effect. Formal acceptance false.
