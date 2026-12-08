---
id: BUG-SUB-081
type: bug_subtask
title: REST073 v8 pager, Private Beta and streaming explanations omit public requirements
status: Closed
created: 2026-12-01
updated: 2026-12-04
priority: High
assignee: qa-engineer
reporter: qa-engineer
time_spent_hours: 0.008
---

## Severity and version
High; synthetic current-host candidate `55926d6c752c3b69b7481946ca518991347f6028`, frozen reader v8 answer SHA-256 `f5313f4ee274af4c8f54aae85faac11af49ac9f2c21206348a3f03f8954eac18`. SDK 1.101.0/MockTransport; no tenant effects.
## Reproduction
Run `python -B .ept/tmp/testexec067_verify_v8_submission.py` (48+445/868 binding passes), then inspect six dimension decisions in frozen v8 answer. Independent full-scope review TESTEXEC-067 `20261201-040709-@tech-lead` identifies 206 disjoint affected rows; private score report SHA-256 `b9f65eae38d3565320bb4d3fee71232bcce2fd5f2ed927bbfa6285129fd1172a` is mechanical only.
## Expected
Public pager prompts require explaining why ordinary item iteration cannot bound empty pages and when raw page helper is needed. Eleven Private Beta operation contracts require explicit administrator feature enablement separate from grants. Two binary download prompts require SDK `with_streaming_response`, `iter_bytes(chunk_size=16)`, 30-second timeout and 64-byte cap.
## Actual
All 112 pager annex rows omit ordinary iterator/empty-page distinction. Ninety-two rows involving 11 Private Beta operations omit enablement in prerequisite decisions. Two binary synthetic download rows omit streaming API and chunk size in exact steps. Prior v7 defects repaired, but these 206 rows remain semantically incomplete despite mechanical 493/493 PASS.
## Acceptance criteria
- Preserve frozen v8 answer and private score.
- Same independent reader writes a versioned answer using only public packet and observed traces, with case-specific six-dimension decisions for 206 rows.
- QA binds exact new bytes; distinct Tech Lead reviews all 493 rows and 2,958 dimensions before closure.
## Related documentation
TESTEXEC-067; indexed BA-DES-015/SA-DES-014, public annex prompts and staged guides.
