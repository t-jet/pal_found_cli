---
id: QUESTION-223
type: question
title: Define TESTEXEC-067 phase-two reader execution and observation contract
status: Closed
addressed_to: tech-lead
created: 2026-12-01
updated: 2026-12-01
priority: High
assignee: tech-lead
reporter: qa-engineer
time_spent_hours: 0.5
---

# QUESTION-223: Define TESTEXEC-067 phase-two reader execution and observation contract

## Question

Must the same approved v4b reader produce 48 per-operation and seven annex observations through a guarded SDK 1.101.0 MockTransport run, or may it derive decisions from supplied ordered events and leave unexecuted observation fields null? If execution is required, approve the exact launcher, host hash, public stage allowance, output and trace schema, same-process DNS/socket/HTTP/child/file controls, limits, and QA-to-reader trace handoff.

## Acceptance criteria

- State which observation fields require actual guarded execution and which may be derived from supplied public events.
- Name the allowed launcher and actor who runs it, with same-process control evidence and request/page/item/byte/time limits.
- Define reader output and QA trace schemas, evidence freeze and handoff order, and null treatment for unobserved values.
- Keep private oracle, provider table, scorer and author scripts outside the reader stage; make no live tenant-effect claim.

## Research done

- Q215 comment `20261130-142716-@tech-lead` permits execution or reasoning from supplied events, yet the approved v5 template has null observed wire, result, closure and annex slots.
- Historical `reader_submit_v4.py` ran SDK MockTransport with a DNS patch. Separate host preflight controls did not bind socket and HTTP denials to that reader process.
- `reader_host_v3.py` SHA-256 `db7e5c3cc3d86d859d3794b0b563d20af51e6cc765ac0f23490190f2793a207a` supports one submitted `invoke()` or annex `run()` under an audit hook and patched network controls; no approved full 48+7 execution plan or trace relay is recorded.
- Current v4 phase-two packet review is `20261201-003755-@tech-lead`, phase-one semantic PASS is `20261201-005444-@tech-lead`, and phase-two preflight is `20261201-005647-@qa-engineer`. Public projection SHA-256 `c1e13a8a447fc6e2648217f51a918080f6dfb1a54dafe0bf6adfbde08690d34a`. No phase-two reader was dispatched.
- Detailed research and architecture implications are recorded in QUESTION-223 comment `20261201-010026-@qa-engineer`.

## Related documentation

- `.ept/docs/document_index.md`: indexed SA-DES-014 and BA-DES-015.
- `.ept/docs/deliverables/architecture/SA-DES-014-offline-development-knowledge/verification-and-delivery.md`, sections 3.1–3.3.
- `.ept/docs/deliverables/business_design/BA-DES-015-offline-development-knowledge.md`, sections 2 and 6.
- TESTCASE-067, TESTEXEC-067 and Closed QUESTION-215.

## Notes

Parent TESTEXEC-067 prior status: In Progress. `LINK-02293` blocks phase-two disclosure until this answer and its execution evidence are reviewed.
