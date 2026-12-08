---
id: BUG-SUB-066
type: bug_subtask
title: Ontology QA stage includes untracked bytecode and lacks same-process fake transport
status: Closed
created: 2026-12-01
updated: 2026-12-01
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.1
---

## Scope and severity
High QA acceptance evidence defect at skills candidate 55926d6c752c3b69b7481946ca518991347f6028; linked TESTEXEC-066. No Ontology guide defect established.

## Reproduce
1. Compare exact staged file set .ept/tmp/testexec066_ontology_1201/stage/pal-found-dev against git tracked .agents/skills/pal-found-dev at si10. Stage has 4,378 files; Git has 4,376.
2. Inspect extra examples/rest/common/__pycache__/bounded_pages.cpython-311.pyc SHA-256 a7b990bf923ef5744eacce8aa63d9b59cd4f7e8f551d0cd0b5cb32dac101efb6 and mock_transport.cpython-311.pyc SHA-256 fe5118030095c56de6633574504380a5268d0ce550bd59087499b36acc460a46. Both predate packet and first reader at 22:25 UTC; code objects embed absolute si10 source paths.
3. Run documented operator preflight.py and Node controls. Their logs show fixture positives and DNS/socket/HTTP denials, but no explicit fake-transport success in same fixture process required by Q203 comment 20261201-001431.

## Expected
Owning-skill stage must contain exactly tracked Git blobs and public packet, reject extras, and bind full file inventory. Each used fixture runtime must show same-process fake-transport positive plus observed public-network denials before independent blind reader acceptance. Report actual time.

## Actual
Stage contains two untracked bytecode files exposing source-worktree paths. Same-process fake transport positive is absent. Prior 35/36 and composite 36/36 reader scores remain historical only. TESTEXEC-066 must stay In Progress.

## Correction and verification
Rebuild tracked-only stage, verify every path/hash and zero extras, run same-process controls, dispatch new blind reader and independent review. Preserve old reader bytes and scores.
