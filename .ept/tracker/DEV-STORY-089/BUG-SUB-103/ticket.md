---
id: BUG-SUB-103
type: bug_subtask
title: REST089 v14 A01-A06 annex observations diverge from frozen comparator
status: Closed
created: 2026-12-04
updated: 2026-12-04
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.0067
---

# REST089 v14 A01-A06 annex observations diverge from frozen comparator

## Severity and version
High. Frozen v14 reader metadata SHA-256 bad266712fb4b3dc4a903b10550d9805a08eb5d4d02050e5db41c177ac82927b on old 4,371-file public stage; host flow SHA-256 0dfda8daafa85b462e153836147d971500f3f4742b0915d1210ccafc774d0adf.

## Reproduce
Run guarded collect command in TESTEXEC-083 comment 20261204-223303-@qa-engineer. Read `REST089-A01.observed.json` through `REST089-A06.observed.json` under `.ept/tmp/rest089_host_v14_collect/reader_assessor_runtime/`. Per-case hashes and verdicts are in QA audit `.ept/tmp/rest089_exec083_v14_qa_audit/qa_technical_audit_v14.json` SHA-256 e838485b329e009a8e6517cb32f90465bfa875a9b6dbeade7de4c78fb7db97d0. Compare public `reader_prompts_v3.json` and `full_runner_v3.py::validate_annex_semantic_observations`.

## Expected versus actual
Public top-level observation key sets match all six annexes. Nested meanings require independent source/public-task review; root cause unassigned. A01 FAIL `KeyError: cursor` trace df202f4eebe8080efe46cedfb5e60be105011d5f0b46254daa477c366a77fd11; A02 `handled` cfab907c922c1e0ae29fe31b50da3e8649f874a7c1b540ead62bf398cff9add2; A03 `query` c0508fbd045a30f130abb55db13b7ad2130fb35b8f36b2a7fdf03c318c022496; A04 comparator rejected a86bb5f0fbb120c14511fa751b0e514fc8a9d93da26dc000f860361bac6539eb; A05 comparator rejected 7a0a29b7dd841432bc8cf14b42889cbceae1bc5d1fda3a39c4df0dc3eda9b8; A06 `remaining_chunks_consumed` ca0572f0bafab20b92b1c394946c3cbaf882519c230437636af1fb3106f3b3f1. Expected reviewed public synthetic lifecycle evidence accepted by source-grounded comparator. Actual six technical FAIL, 550/557 overall.

## Acceptance criteria
- Tech Lead maps six actual traces to public task, SDK source and approved comparator, classifying reader defects versus withheld comparator overreach without private leakage.
- Version only reviewed reader/public feedback or comparator scope; preserve v14 failure.
- Fresh guarded full 49-case/557-probe retest, exact identity/hash audit and independent technical review precede semantic review.

## Evidence and links
TESTEXEC-083 manifest `.ept/tmp/rest089_host_v14_collect/qa_observations_v14.json` SHA-256 9be9adbd5ee29abc6ae185c5987eb5f040017aeccc1be3709e1b07317aa6df45. Existing BUG-SUB-091 covers semantic annex gaps; this ticket isolates v14 technical mismatch. Contains LINK-02435, RelatesTo LINK-02436, Blocks LINK-02437. No tenant effect. Formal acceptance false.
