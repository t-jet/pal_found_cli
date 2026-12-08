---
id: BUG-SUB-086
type: bug_subtask
title: REST073 v10 answer reports selected clients open across 48 operations
status: Closed
created: 2026-12-04
updated: 2026-12-04
priority: High
assignee: qa-engineer
reporter: qa-engineer
time_spent_hours: 0.009
---

# BUG-SUB-086: REST073 v10 answer reports selected clients open across 48 operations

## Description

## Severity and version
High; synthetic current-host candidate 55926d6c752c3b69b7481946ca518991347f6028, SDK 1.101.0, fresh v10 answer SHA-256 df758d781b6af2b28eff0c39f2b03eafd6071723d4b168239bbedd04e6d295bd. No tenant effect.
## Reproduction
Run pinned .ept/tmp/feature015_shared_cli_qa_env/Scripts/python.exe -B .ept/tmp/testexec067_verify_v10_fresh_submission_v2.py, then approved private scorer .ept/tmp/testexec067_private_score_v10_fresh_v2.py. Inspect TESTEXEC-067 20261204-162023-@qa-engineer and private report .ept/tmp/testexec067_semantic_reader_v10_fresh_20261204/private_score_candidate_v10b.json SHA-256 91c65ee90648fdcf90a6f9e88d3c448a442e19ef84777243d68eccea3f977e23.
## Expected
For each of 48 operation rows, answer client_closed reflects selected sync or async client closure in bound v6 guarded traces. Exact 868 trace bindings and six semantic decisions remain.
## Actual
All 48 answer rows set response_closed=true and client_closed=false. Approved mechanical scorer reports response_client_closed=false on all 48; operation technical PASS 0/48. V6 technical aggregate records selected client closed.
## Acceptance criteria
Preserve frozen v10 answer and score. Distinct Tech Lead confirms public observed closure versus private scorer interpretation. After approved public-only feedback, independent reader writes versioned corrected answer bound to v6 observations. QA retests all 48 and obtains independent full 493-row/2958-dimension review before closure.
## Related
TESTEXEC-067; indexed BA-DES-015/SA-DES-014; public phase-two packet v3.

## Acceptance Criteria

- [ ] TODO: Define acceptance criteria

## Related Documentation

TODO: Add links to related documentation

## Notes

TODO: Add any additional notes
