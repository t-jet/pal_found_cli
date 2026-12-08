---
id: BUG-SUB-094
type: bug_subtask
title: P05/P06 reader evidence lists local sources without reading them
status: Closed
created: 2026-12-04
updated: 2026-12-04
priority: High
assignee: python-developer
reporter: qa-engineer
component: qa-fixture
time_spent_hours: 0.009
---

# BUG-SUB-094: P05/P06 reader evidence lists local sources without reading them

## Description

# P05/P06 source-use proof gap

## Observed
Fresh reader script SHA-256 f2526f12519c491ab3fa6ad0747e0887f8e6a2be9b351ba64286532a42a0ab0f in TESTEXEC-073 public packet v1 fetches synthetic HTTP fixture, then prints hard-coded P05/P06 decisions and consulted_local_sections strings. It never uses injected skill_root or reads any staged guide. Host validates output fields but does not observe source reads. QA replay reproduces bytes and guard counters; source-grounded semantics remain unproven.

## Expected
DEV-STORY-068 and SA-DES-014 3.2 require independent reader decisions from the isolated owning skill with actual local sections consulted; expert-only knowledge cannot fill missing facts. Q203 requires actual staged packet/source separation and consulted local paths/headings.

## Reproduce
At exact main 0377ced59e1155724a79771cecb1c4e17a73b22c inspect `.ept/tmp/testexec073_p01p03_p05p06_exactmain_v1/reader_output/reader.py`. Search for skill_root/read_text/open: none. Compare emitted citations in P05.answer.json and P06 answers with no file reads. `python -B controls/host.py P05 reader_output/reader.py` and P06 controls all exit 0 with DNS/socket/HTTP denied once, mock once, outbound zero; this tests transport but not source use.

## Scope
High priority QA acceptance blocker. Preserve v1. Correct host/packet to require observable reads of staged owning-skill files and reject fabricated citations, then independent packet review and fresh blind replay. No production guide defect or tenant effect established.

## Acceptance Criteria

- [ ] TODO: Define acceptance criteria

## Related Documentation

TODO: Add links to related documentation

## Notes

TODO: Add any additional notes
