---
id: QUESTION-241
type: question
title: REST089 A09 hash count versus published reader task
status: Closed
addressed_to: architect
created: 2026-12-05
updated: 2026-12-05
priority: High
assignee: architect
reporter: qa-engineer
time_spent_hours: 0.1
---

# QUESTION-241: REST089 A09 hash count versus published reader task

## Question
Frozen public A09 asks reader to verify case identities, standalone navigation, source attribution and boundaries. Public return schema names `reader_hashes` without specifying a digest map or expected-digest comparison. V17 reader code hashes all 4,371 public files but returns count 4,371. Reviewed private Q238 rubric `success_checks` says verify each reader hash; v16b v3 score holds this dimension PENDING. Does computing all hashes plus independent G1 manifest comparison satisfy the published task, or must QA version a public task/output schema and run a fresh reader before scoring? State reader and assessor obligations and whether count-only is a reader defect.

## Research done
Indexed BA-DES-015 and SA-DES-014; BUG-SUB-092 comments 20261204-171451, 192727, 195307, 195619, 212335 and 20261205-001553; Closed Q238/Q240; frozen public prompt SHA-256 83ebc743e79e015c61391f145922e83e7859f2a1ff95b3779e982ebe94e47ad2; V16b v3 semantic report SHA-256 e068cd3b436bfc5eea9edf2d0ee4ff4eaec8df3c9136b4c16ce30843; V17 A09 code lines 70 and 114-126. Duplicate question search found none.

## Acceptance criteria
- [ ] Architect decides reader and assessor obligations for A09 success_checks under frozen public task.
- [ ] QA versions private rubric or public task as directed, then obtains independent review before score.

## Related documentation
- BA-DES-015 sections 3 and 5.
- SA-DES-014 verification-and-delivery sections 3.1 to 3.3.
