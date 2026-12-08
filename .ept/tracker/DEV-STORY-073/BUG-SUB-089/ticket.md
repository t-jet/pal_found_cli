---
id: BUG-SUB-089
type: bug_subtask
title: Governance reader misclassifies read-only batch POST as mutation uncertainty
status: Closed
created: 2026-12-04
updated: 2026-12-04
priority: High
assignee: qa-engineer
reporter: qa-engineer
time_spent_hours: 0.008
---

# BUG-SUB-089: Governance reader misclassifies read-only batch POST as mutation uncertainty

## Description

## Defect
Affected candidate: 55926d6c752c3b69b7481946ca518991347f6028; reader answer v11 SHA-256 a110cbe11de162a36d4106b77fbfa2f1049e81aaf0aef10f28e7b7a8bd5f7d5f. TESTEXEC-067 independent semantic review 20261204-165644-@tech-lead, result SHA-256 3870447740acd9b655e0ccb57789c6a02fccac42d5ea7bc83298170746044640.

## Reproduction
Inspect failure/recovery response for R073-O06 Folder.get_batch, R073-O22 Resource.get_batch, R073-O24 Resource.get_by_path_batch in frozen v11 answer and compare with staged public operation pages plus v6 observations. The answer says Mutation response uncertainty requires authorized exact-identity readback or owner reconciliation for each.

## Expected
These operations fetch resources, using POST for lookup-body transport. Explain read response uncertainty and a separately authorized bounded read attempt, without write-state reconciliation or automatic unsafe replay. Preserve trace facts and source silence.

## Actual
All three failure/recovery dimensions semantically FAIL: read-only lookup described as mutation uncertainty. Other 2,955 dimensions PASS; technical 493/493 PASS, semantic approval false. No live tenant claim.

## Acceptance criteria
Freeze public-safe feedback after independent disclosure review; same independent reader corrects only three affected failure/recovery decisions in a versioned answer, preserving other answer rows and v6 trace references; QA structural/private technical score and independent full semantic reviewer verify exact 493 rows and 2,958 dimensions before closure. Keep prior v10/v11 answers/reports intact.

## Acceptance Criteria

- [ ] TODO: Define acceptance criteria

## Related Documentation

TODO: Add links to related documentation

## Notes

TODO: Add any additional notes
