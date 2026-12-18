---
id: BUG-SUB-129
type: bug_subtask
title: Multi-ID verifier rejects approved Schedule packet and permits private public files
status: Closed
created: 2026-12-16
updated: 2026-12-16
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.6
---

# BUG-SUB-129: Multi-ID verifier rejects approved Schedule packet and permits private public files

## Description

## Scope and severity
High: blocks formal Purpose supplement verification on candidate 4f82928e54849f6077b16ad49ae16ed05ce0bad6. Test execution: TESTEXEC-063.

## Reproduce
At 4f82928, invoke verify_batch_packet with immutable Schedule public packet SHA-256 ac16bee32f4710ac3838371a9b4e78c146b2fd69ee0f0f18b87b40d7236119f1, task SHA-256 91bc4dfd19f118e086abb41267380f98364d800ecb918357a148842be6941ca2, inventory SHA-256 edc727233b90984d6200028a88bc44fe08bbe9767e9d23e5d7a86b2a92e585f5. Actual: AssertionError F075-23: invalid batch IDs. Task case_ids is approved ID-to-operation mapping. GroupMember 854f37c7 and MarkingMember a5c4cbc8 pass.
On original GroupMember packet, append private/rubric.json or private/expected.json to public_file_set and call verify_batch_packet. Actual: both altered packets accepted. The verifier only tests required public files as subset. Shared answer is checked for nonempty bytes, without per-ID cited content binding.

## Expected
Accept all three original approved packet shapes without reconstruction. Reject private or extra public files and copied sibling PASS content. Preserve distinct per-ID receipts and single-case compatibility per Architect DEV-065 20261216-133232 and QA TESTEXEC-063 20261216-133209. No formal credit until independent replay and full receipts.

## Acceptance Criteria

- [x] Original immutable GroupMember 854f37c7, MarkingMember a5c4cbc8 and Schedule ac16bee3 packet shapes verify at exact committed descendant 5f16d14. Schedule case_ids mapping is accepted; legacy singular v2 verification remains supported.
- [x] Verifier rejects missing, duplicate or unapproved IDs; stale candidate, task, inventory or contract hashes; missing or duplicate public paths; private task or inventory paths; extra private/rubric or private/expected paths; false synthetic fixture digests and absent fixture bytes.
- [x] Each ID cites a unique span of the original shared answer containing its whole method token. Copied sibling span, address-only substring, short span and wrong method reject. Score binds operation ID, case ID, original answer SHA and excerpt SHA; reviewer approval binds answer and score hashes.
- [x] Independent Tech Lead exact-commit review PASS (comment 20261216-141023-@tech-lead) and detached QA replay PASS (comment 20261216-141703-@qa-engineer): 9 valid controls accepted, 38 malformed controls rejected, pinned SDK 1.101.0 focused and REST guard suite 132/132 passed.
- [x] QA verification records the boundary: formal supplement credit requires independent per-ID semantic judgment and archived immutable answer, score, approval and source receipts. A whole-method-token paragraph may still be semantically irrelevant; verifier syntax PASS alone grants no formal or G7 credit.

## Related Documentation

- [FEATURE-015 business design](../../../docs/deliverables/business_design/BA-DES-015-offline-development-knowledge.md)
- [FEATURE-015 technical design](../../../docs/deliverables/architecture/SA-DES-014-offline-development-knowledge.md)
- [FEATURE-015 topic acceptance cases](../../../docs/deliverables/qa/FEATURE-015-topic-acceptance-cases.md)
- DEV-065 Architect compatibility decision, comment 20261216-133232-@architect; TESTEXEC-063 QA compatibility controls, comment 20261216-133209-@qa-engineer.

## Notes

The checked mechanical criteria describe this verifier defect only. Final Purpose acceptance remains with TESTEXEC-063 and independent reviewers.
