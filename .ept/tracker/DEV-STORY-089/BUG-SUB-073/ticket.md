---
id: BUG-SUB-073
type: bug_subtask
title: REST089 OP24 assessor rejects valid ArrowTableResponse subtype
status: Closed
created: 2026-12-01
updated: 2026-12-05
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.05
---

# BUG-SUB-073: REST089 OP24 assessor rejects valid ArrowTableResponse subtype

## Description

## Defect
V2 formal TESTEXEC-083 collect returns a valid SDK `ArrowTableResponse` for SQL `get_results` ordinary sync and async. It has expected Arrow schema and row `{order_id:23, amount:9.5}`, one GET mock request, correct response closure. Frozen comparator requires exact `result_type == TableResponse` and rejects subtype despite `isinstance(value, core.TableResponse)` normalization.

## Severity and affected version
High acceptance gate false negative. Windows PowerShell, Python 3.11.9, foundry-platform-sdk 1.101.0; flow SHA-256 `a982787933f9d60d53215e85fdb4c6f5e30f56ce9511a4401892ecdafd759c16`; revision 7 SHA-256 `70f4ec4c1a32367bbe512ccb12f6a3a24d5fcaa76c9898db29ca2086300afa62`.

## Reproduction
Read v2 `.ept/tmp/rest089_host070_071_candidate/qa_observations_v2_20261201.json` SHA-256 `21e9a587bc402aa0711af41f9291069b481e94ad5eeb0e21442441113d9bee9a`, REST089-OP24 sync_ordinary and async_ordinary success. Both observed files report `result_type: ArrowTableResponse`, expected schema/rows, and `approved comparator rejected observation`. Compare `full_runner_v3.py` ordinary ARROW_TABLE exact string assertion. Tech Lead classification TESTEXEC-083 comment `20261201-025905`.

## Expected
Accept the documented SDK table response subtype with verified schema, rows, request and closed response.

## Actual
Two valid ordinary observations fail exact class-name comparison.

## Acceptance criteria
- Narrowly correct comparator for SDK 1.101.0 table subtype; keep rows/schema/request/closure assertions and revision 7 provenance.
- Independent Tech Lead reviews exact comparator/flow hash and negative controls for wrong table or unclosed response.
- QA retests OP24 sync and async ordinary plus related modes, preserving v2 first result and reader bytes.

## Reference
TESTEXEC-083 comment `20261201-025529-@qa-engineer`; no tenant effect.

## Acceptance Criteria

- [ ] TODO: Define acceptance criteria

## Related Documentation

TODO: Add links to related documentation

## Notes

TODO: Add any additional notes
