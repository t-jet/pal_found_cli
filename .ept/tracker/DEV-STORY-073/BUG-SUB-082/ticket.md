---
id: BUG-SUB-082
type: bug_subtask
title: REST073 binary reader uses 1-byte chunks instead of required 16-byte chunks
status: Closed
created: 2026-12-01
updated: 2026-12-04
priority: High
assignee: qa-engineer
reporter: qa-engineer
time_spent_hours: 0.004
---

## Severity and version
High; synthetic current-host candidate `55926d6c752c3b69b7481946ca518991347f6028`, frozen reader v5 code SHA-256 `d5167a2203620e1fe91de0f23f711a09a9bad74178dcff843a302d814eb342f1`; all 868 technical traces use this code. SDK 1.101.0/MockTransport; no tenant effects.
## Reproduction
Inspect `.ept/tmp/testexec067_reader_adaptations_v4b/reader_v5.py` lines 89 and 98; both sync and async stream calls use `chunk_size=1`. Read public `.ept/tmp/testexec067_current_stage_v4_20261201/phase2_transport/task/annex_input_v3.json` branches `binary-synthetic-download-26` and `binary-synthetic-download-65`: each requires SDK `with_streaming_response` and `iter_bytes(chunk_size=16)`, timeout 30, synthetic 64-byte cap. Frozen v5 guarded traces record retained bytes and closure but do not expose iterator chunk argument.
## Expected
Reviewed reader code invokes `iter_bytes(chunk_size=16)` for these two public branches, with bounded 30-second/64-byte behavior and fresh guarded traces. Changed code and traces receive independent Tech Lead byte review before semantic score.
## Actual
Reviewed code used 1-byte chunks. A semantic answer saying 16-byte chunks would describe unobserved behavior. Current technical PASS establishes byte cap and closure only.
## Acceptance criteria
- Preserve v5 reader code, all prior trace sets and semantic answers.
- Reader author receives public-only correction, writes versioned code; QA and independent Tech Lead review exact bytes.
- Execute targeted binary probes then uniform keyed inventory under one reviewed code SHA; freeze trace/projection, obtain independent technical review, then fresh semantic answer and full review.
## Related documentation
TESTEXEC-067; public binary annex prompt and staged client-behavior guide.
