---
id: BUG-SUB-078
type: bug_subtask
title: REST073 v7 operation and annex recovery decisions miss public branch conditions
status: Closed
created: 2026-12-01
updated: 2026-12-04
priority: High
assignee: qa-engineer
reporter: qa-engineer
time_spent_hours: 0.006
---

## Severity and version
High; synthetic current-host candidate `55926d6c752c3b69b7481946ca518991347f6028`, frozen reader v7 answer SHA-256 `07e26aa7bc865353531c9bb9199b922703172ca26ae7406f531d17f649e894c4`. SDK 1.101.0/MockTransport; no tenant effects.
## Reproduction
Run `python -B .ept/tmp/testexec067_verify_v7_submission.py` (exact 48+445/868 binding passes), then inspect six dimension decisions in frozen v7 answer. Independent full-scope review TESTEXEC-067 `20261201-035325-@tech-lead` names 58 affected rows; private score report SHA-256 `5996905ef4e9ada71e90b0bc442f284b90a6924bb8bdbd8dbab5a8ff2a617fb2` is mechanical only.
## Expected
Public cases and annex prompts require operation-specific finite recovery; J13 restore SDK prose versus declared-error conflict and branch-specific exact-RID/no-second-POST decisions; website requested versus observed version mismatch and owner followup; two HTTP409 conflicts no overwrite/replay or atomicity inference; four binary upload branches owner-approved ZIP/application prerequisite before live transfer.
## Actual
All 48 operation rows share one generic failure/recovery tail. Three J13 restore rows omit conflict, state comparison and no-second-POST rule. Website mismatch cites restore and omits exact versions. Two conflict 409 rows discuss invalid list length before HTTP. Four upload rows omit artifact/application approval. Mechanical 493/493 row PASS cannot establish semantic acceptance.
## Acceptance criteria
- Preserve frozen v7 answer and both scorer reports.
- Same independent reader writes a versioned answer using only public packet and observed traces, with branch-specific six-dimension decisions for 58 rows.
- QA binds exact new bytes; distinct Tech Lead reviews all 493 rows and 2,958 dimensions before closure.
## Related documentation
TESTEXEC-067; indexed BA-DES-015/SA-DES-014, public cases/annex prompts and staged guides.
