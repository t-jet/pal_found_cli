---
id: BUG-SUB-130
type: bug_subtask
title: Formal supplement integration passes operation ID to case-ID batch verifier
status: Closed
created: 2026-12-16
updated: 2026-12-16
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.4
---

# BUG-SUB-130: Formal supplement integration passes operation ID to case-ID batch verifier

## Description

## Scope and severity
High: blocks formal Purpose supplement verification for approved multi-ID packets under DEV-065. TESTEXEC-063 owns test evidence.

## Reproduce
At exact GroupMember evidence commit 73f263c, run focused two-row formal verification for F071-09 and F071-11 using original approved shared packet and reviewer-owned approvals. In tests/fixtures/offline/rest-acceptance/formal_domains.py, verify_v2_supplements passes operation identity v2.admin.GroupMember.add to verify_batch_packet. That helper builds approved from task case_ids F071-09/F071-11 and asserts identity in approved at line 690. Result: AssertionError unapproved batch ID. BUG-SUB-129 standalone packet controls use case identity, so they missed this integration path.

## Expected
Map current operation to its approved case ID before checking batch membership and per-case contract hash; preserve operation-ID binding in technical/source/semantic receipts, original public packet bytes, single-case compatibility and negative missing/duplicate/unknown ID controls. Full 14-ID manifest remains pending; no formal/G7 credit from the fix alone.

## Actual
Valid GroupMember packet rejected before receipt conjunction despite reviewed original packet and F071-09/F071-11 approvals at 73f263c.

## Acceptance criteria
- Focused original GroupMember, MarkingMember and Schedule shared packets verify per operation with exact case-ID-to-operation mapping.
- Unknown/mismatched case ID or contract, duplicate/missing ID, sibling copied span, private public path still reject.
- Independent Tech Lead review and QA detached replay document exact commit, positive and negative controls.
- Historical evidence remains unchanged; final formal/G7 gate remains held until all required receipts and full manifest pass.

## Related documentation

- BA-DES-015 and SA-DES-014, indexed in `.ept/docs/document_index.md`.
- DEV-065, TESTEXEC-063 and BUG-SUB-129 review evidence.

## Notes

Full 14-ID manifest and G7 remain pending.
