---
id: BUG-SUB-138
type: bug_subtask
title: REST catalog compound references hide Missing and add Literal edges
status: Closed
created: 2026-12-28
updated: 2027-01-01
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.02
---

# BUG-SUB-138: REST catalog compound references hide Missing and add Literal edges

## Severity and version

High. Skills commit `2db638192137d7c32fc68c133f93e52509f1c9eb`; `scripts/offline_rest_catalog.py` SHA-256 `029c62981c4c5fafced71435a0eb91d695798b326b6685618a8a932265d4d050`; SDK 1.101.0.

## Reproduction

Run the approved `TESTCASE-063` revision 4 C063-05 probe `.ept/tmp/testexec063_c05_probe.py` (SHA-256 `2302fc8f1cfc1ab73a32fa13994351fc24e7d0dcbfeb33251165e960b000ed48`) against exact source. QA results `.ept/tmp/testexec063_c05_results.json` SHA-256 `594e0377c86066fb9d4baf87bebb74b260d478f8f3aa870024caedc8d6889d31`: 1/4 pass, Python 3.11.9, synthetic AST only, no network or tenant calls.

## Expected versus actual

- `list[Known | Other]`: both model edges; actual both (pass).
- `list[Known | Missing]`: named unresolved-definition error for `Missing`; actual silently retains only `Known` (fail).
- `Literal[Known]`: no model edge; actual adds `Known` (fail).
- `tuple[Known, Literal[Other]]`: only `Known` edge; actual adds `Other` (fail).

## Acceptance criteria

- Classify type-reference AST positions and exclude `Literal` values from model edges.
- Reject unresolved model-like forward targets with named diagnostic where source context requires closure. Preserve legitimate imported primitives and non-model strings.
- Pass four approved C063-05 cases plus focused unit tests for nested references, valid aliases and non-model strings.
- Reconcile corrected source closure and existing 3,251-symbol / 425-operation output without changing historical accepted ledger verdicts before independent review.
- Obtain independent technical review and QA retest against exact fix commit. Keep TESTEXEC-063 formal acceptance pending until its own DoD is met.

## Related documentation

- `.ept/docs/deliverables/development/FEATURE-015-rest-authoring-contract.md` (core ownership and compound forward-reference closure).
- `.ept/docs/deliverables/architecture/SA-DES-014-offline-development-knowledge/sdk-baseline.md` (independent reconciliation).
- `.ept/docs/deliverables/architecture/SA-DES-014-offline-development-knowledge/verification-and-delivery.md` (G3 closure review).
- `DEV-STORY-069`, `TESTCASE-063` C063-05 and `TESTEXEC-063`; Architect defect review comment `20261228-234539-@architect`.
