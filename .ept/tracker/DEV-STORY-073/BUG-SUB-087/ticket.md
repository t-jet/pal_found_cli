---
id: BUG-SUB-087
type: bug_subtask
title: REST073 v10 multi-page citations fail eight annex heading checks
status: Closed
created: 2026-12-04
updated: 2026-12-04
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.1
---

# BUG-SUB-087: REST073 v10 multi-page citations fail eight annex heading checks

## Description

## Severity and version
High; synthetic current-host candidate 55926d6c752c3b69b7481946ca518991347f6028, SDK 1.101.0, fresh v10 answer SHA-256 df758d781b6af2b28eff0c39f2b03eafd6071723d4b168239bbedd04e6d295bd. No tenant effect.
## Reproduction
Run pinned .ept/tmp/feature015_shared_cli_qa_env/Scripts/python.exe -B .ept/tmp/testexec067_verify_v10_fresh_submission_v2.py, then approved private scorer .ept/tmp/testexec067_private_score_v10_fresh_v2.py. Inspect TESTEXEC-067 20261204-162023-@qa-engineer and private report .ept/tmp/testexec067_semantic_reader_v10_fresh_20261204/private_score_candidate_v10b.json SHA-256 91c65ee90648fdcf90a6f9e88d3c448a442e19ef84777243d68eccea3f977e23.
## Expected
Each of 493 scored rows provides a concrete local staged page and existing heading for all six dimensions. Public task requires source citation; scorer must evaluate the cited format correctly.
## Actual
Six J13 and two retry unknown-write annex rows combine several page-qualified citations into one local_section value. Private scorer cite_check treats the whole prefix as a single page and reports heading failure for all six dimensions in these eight rows. Annex technical PASS 437/445. Root cause may be reader citation format or scorer interpretation; independent Tech Lead must decide against public task and staged pages.
## Acceptance criteria
Preserve frozen v10 answer and score. Independent Tech Lead reviews public citation contract and private rubric, records root cause, and approves any public-only feedback or scorer correction before retest. QA retests eight rows and obtains full 493-row/2958-dimension review before closure.
## Related
TESTEXEC-067; indexed BA-DES-015/SA-DES-014; public phase-two packet v3.

## Acceptance Criteria

- [ ] TODO: Define acceptance criteria

## Related Documentation

TODO: Add links to related documentation

## Notes

TODO: Add any additional notes
