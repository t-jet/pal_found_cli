---
id: BUG-SUB-072
type: bug_subtask
title: Governance length-1000 reader traces mismatch public batch bodies
status: Closed
created: 2026-12-01
updated: 2026-12-04
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.01
---

## Severity and affected version
High QA blocker. Candidate 55926d6c752c3b69b7481946ca518991347f6028; reviewed reader v4 SHA 10899cfb2ea526eb162c142ea598d9006a63d7254eb55f0cc9bb8f4dee758186; runner SHA 703dd17fda44c3e83bbd4a152b8c1cd215f01b0cdef6a74434a8a057f4c2dc3c; current Windows host, pinned Python 3.11.9 and SDK 1.101.0.
## Reproduction and evidence
In TESTEXEC-067 uniform guarded run, select public annex validation-access-v1 branches R073-O06-length-1000, R073-O22-length-1000 and R073-O24-length-1000 with reviewed reader_v4.py. Public source: .ept/tmp/testexec067_current_stage_v4_20261201/phase2_transport/task/annex_input_v3.json SHA cf46b2b1a394a902a655fabdacd9402b60ddf4d0b0aa1b964574f8867a2506a2. Exact traces: reader-v4/run-073-a007fefc69edd2f8.json SHA 18b6ad518ef584df63eb4bd596649b6bbfd7f962fb8f4a9ef6bb4171e75ce4c0; run-206-17d6e23075218fae.json SHA 5607946e33e7b27987e17b084ee3a007dcffc6c197190c2b47b184feb39d78be; run-223-b90f3afd2a31e200.json SHA 6aedee48069c64cb331fb940bf845e45b829a8542c389ead72937414867ac745. Frozen semantic output SHA 35bc649971f257cc806d555d82e104e0704d4944b98e5d9c4b6ecb466109b8f0 reports all three.
## Expected versus actual
Public ordered event for each branch has 1000 distinct synthetic RID/path entries. Expected one within-bound SDK POST with body equal to that public list, then response and closure. Actual first submitted entry matches sample_element, but entry at index1 repeats sample_element while public list changes; host raises public fixture body mismatch, surfaced as SDKInternalError. Technical runner marks OBSERVED because one wire request occurred, but semantic within-bound success fails. No live tenant effect.
## Acceptance criteria
- Independent Tech Lead classifies whether public fixture, reader adaptation or host comparison needs correction; preserve all frozen v4 code, traces and submission.
- Version only the approved correction, get independent byte review, rerun three boundary branches and required full inventory under a clear provenance policy.
- Produce fresh semantic answer and independent score; do not treat technical aggregate PASS as these three semantic PASS.
## Related documentation
Indexed FEATURE-015 REST authoring contract, TESTEXEC-067 public phase-two packet, SA-DES-014 REST verification.
