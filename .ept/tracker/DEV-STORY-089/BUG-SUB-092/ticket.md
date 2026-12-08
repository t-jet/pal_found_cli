---
id: BUG-SUB-092
type: bug_subtask
title: REST089 private annex rubric exceeds frozen public tasks
status: Closed
created: 2026-12-04
updated: 2026-12-05
priority: High
assignee: python-developer
reporter: tech-lead
time_spent_hours: 0.15
---

# BUG-SUB-092: REST089 private annex rubric exceeds frozen public tasks

## Description

# Defect
TESTEXEC-083 independent semantic review v2 SHA-256 e983b3fd437d21d853e1f7f7b9772114b9347a15c54d3cebea80acb75092368b found six PENDING_RUBRIC_CONFLICT dimensions: REST089-A02 complete_inputs_results, A04 capability_lifecycle, A05 failure_recovery, A06 complete_inputs_results and failure_recovery, A09 complete_inputs_results. Public A09 schema defines resource_leaves as sorted contract/model definition paths, while private rubric demands eight resource guide leaves. Other held rubrics require unprompted next-read values, dry-run, typed-error injection, async-for-only syntax or decode-error/cancel branch. Private exact A03 encoded ID is also absent from public prompt and must not be used as reader failure.

## Expected
QA versions private rubrics and any public fixture needed so each scored branch is publicly prompted and output schema-compatible. Keep v1/v2 reviewer artifacts and original v6 observations immutable. Do not send private oracle detail to blind reader.

## Validation
Diff every revised pass/fail clause against exact public prompt and field rule, rerun negative/adverse scorer controls, bind new case/prompt/scorer hashes, and obtain independent review before rescoring six held dimensions. Separate reader mistakes from test-author contract defects. Formal acceptance remains false.

## Acceptance Criteria

- QA private clauses for affected annex dimensions match the frozen public task, given values and output schema; hidden demands are excluded.
- Developer scorer binds the reviewed clause, original case, public prompt, reader submission and guarded observations, with positive and adverse controls.
- Tech Lead independently reviews clause and scorer changes before QA rescoring.
- QA records scoped verdicts for all six original held dimensions. Reviewed V18 v6 SHA-256 cf892d8a9b2841268d36199ac0374ec3be150add7e48737741ef930c7581d45c reports all six PASS_SCOPED.
- Preserve prior reports, public reader packet and submissions. A scoped rubric correction does not establish formal REST089 acceptance.

## Related Documentation

- .ept/docs/deliverables/business_design/BA-DES-015-offline-development-knowledge.md
- .ept/docs/deliverables/architecture/SA-DES-014-offline-development-knowledge/verification-and-delivery.md
- QUESTION-240 Architect answer 20261204-195005 and TESTEXEC-083 QA evidence.

## Notes

- V18 v6 resolves the A06 complete_inputs_results rubric hold under Q240. Other reader failures and A08 source-meaning limits remain with TESTEXEC-083, outside this private-rubric fix.
