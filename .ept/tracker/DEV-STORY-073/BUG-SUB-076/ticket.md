---
id: BUG-SUB-076
type: bug_subtask
title: REST073 v5 annex citations name a nonexistent client-behavior heading
status: Closed
created: 2026-12-01
updated: 2026-12-01
priority: Medium
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.03
---

## Severity and version
Medium; FEATURE-015 governance synthetic candidate `55926d6c752c3b69b7481946ca518991347f6028`, reader v5 submission SHA-256 `5f763225c6e4fa990f25771c35b833a66625bedf6cce20247b46d049604e4a15`.
## Reproduction
Run `python .ept/tmp/testexec067_private_score_v5.py` after `python .ept/tmp/testexec067_verify_v5_submission.py`. Private score report `.ept/tmp/testexec067_semantic_reader_v5_20261201/private_score_candidate.json` SHA-256 `b0395067653d3ff0af8dd0ddba472ded41c876df11597de41d1e3c48ef5c6225` identifies 305 annex rows with a citation error. Example `R073-O01-HTTP-401` failure/recovery cites `pal-found-dev/references/rest/client-behavior.md :: ## Timeouts, throttling, and uncertain writes`. Exact staged heading is `## Timeouts, throttling and uncertain writes`. Same mismatch affects 288 generic errors, 6 J13, 7 binary, and 4 retry branches.
## Expected
Each of six dimensions cites a heading present in frozen public skill and gives a concrete case decision.
## Actual
305/445 annex rows cite nonexistent comma variant in at least one dimension; 140/445 pass mechanical heading check. Other wire/trace checks passed. Reader evidence defect; stage page need not change.
## Acceptance criteria
- Preserve v5 frozen answer and private score.
- Version corrected reader answer with exact staged heading in every affected citation; keep six independent dimension decisions.
- Rehash and rerun full 48+445 score, bind distinct independent Tech Lead review before QA closure.
## Related documentation
TESTEXEC-067; indexed BA-DES-015 and SA-DES-014. Synthetic current-host SDK 1.101.0/MockTransport only.
