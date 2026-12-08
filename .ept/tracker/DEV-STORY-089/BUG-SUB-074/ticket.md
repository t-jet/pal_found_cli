---
id: BUG-SUB-074
type: bug_subtask
title: REST089 annex comparator requires undisclosed output shapes
status: Closed
created: 2026-12-01
updated: 2026-12-04
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.18
---

# BUG-SUB-074: REST089 annex comparator requires undisclosed output shapes

## Description

## Defect
V2 formal TESTEXEC-083 collect executes all nine frozen annexes after staged-public path correction. Reader returns structured values under each public top-level observation key, yet all nine fail. Private `validate_annex_observations` requires exact nested objects from author evidence for A01-A07/A09; public `reader_prompts_v3.json` names only top-level keys, not nested types/values. A08 privately requires lists of `{qualified_symbol,local_heading,meaning}` while reader returns summary dictionaries and prompt specifies only `model_samples`/`error_samples` keys.

## Severity and affected version
High acceptance gate mismatch. Windows PowerShell, Python 3.11.9, foundry-platform-sdk 1.101.0; flow SHA-256 `a982787933f9d60d53215e85fdb4c6f5e30f56ce9511a4401892ecdafd759c16`; revision 7 SHA-256 `70f4ec4c1a32367bbe512ccb12f6a3a24d5fcaa76c9898db29ca2086300afa62`.

## Reproduction
Read v2 `.ept/tmp/rest089_host070_071_candidate/qa_observations_v2_20261201.json` SHA-256 `21e9a587bc402aa0711af41f9291069b481e94ad5eeb0e21442441113d9bee9a` and A01-A09 observed files. Compare public prompt top-level schemas with `full_runner_v3.py` `annex_expected_observations` and `validate_annex_observations`. A01 expected pagination/import lists vs reader dicts; A07 expected bool/list vs reader dicts; A09 expected int/int/list vs reader dicts. Tech Lead classification TESTEXEC-083 comment `20261201-025905` requests contract reconciliation.

## Expected
Blind reader receives a reviewed public output contract sufficient to produce comparable observations, or assessor scores observable semantic behavior without exact undisclosed author object shapes. Private expected answers remain withheld.

## Actual
All nine annex cases fail; at least A08 and nested A01-A07/A09 schema requirements are undisclosed. A07 denied-egress attempts and A09 link count need separate factual review.

## Acceptance criteria
- Review public annex prompt and private comparator together; publish only neutral field/type contract or amend comparator to accept semantically equivalent observed results.
- Keep private expected values and prior failures withheld from blind reader; preserve frozen reader/first and v2 outputs.
- Independent Tech Lead reviews exact new prompt/comparator hashes and negative controls.
- QA retests all nine annexes under current-host controls and records per-case verdicts; A07 actual denial probes and A09 link count independently resolved.

## Reference
TESTEXEC-083 comment `20261201-025529-@qa-engineer`; no tenant effect.

## Acceptance Criteria

- [ ] TODO: Define acceptance criteria

## Related Documentation

TODO: Add links to related documentation

## Notes

TODO: Add any additional notes
