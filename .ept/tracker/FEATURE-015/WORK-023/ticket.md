---
id: WORK-023
type: workitem
title: Version general REST current asset delta acceptance
status: Closed
created: 2026-12-12
updated: 2026-12-12
priority: High
assignee: architect
reporter: architect
estimated_hours: 4
time_spent_hours: 1.5
---

# WORK-023: Version general REST current asset delta acceptance

## Scope

Define a general, candidate-bound evidence contract for accepted REST operation behavior/example asset changes. Preserve historical formal case/report bytes and the Purpose-only WORK-021 supplement contract. Make verifier rejection exact when a current register pointer is updated without independent current-page evidence.

## Acceptance criteria

- [ ] Deliverable: amend .ept/docs/deliverables/architecture/SA-DES-014-offline-development-knowledge/verification-and-delivery.md with a versioned general current-asset-delta schema, exact JSON keys and PASS values, Git blob/tree/candidate binding, source path derivation from frozen case artifact, role separation, rejection rules and a non-Build negative.
- [ ] Separate machine-verifiable Git evidence from independent Tech Lead and QA validation of tracker comments through the tracker CLI. No verifier access to tracker storage.
- [ ] Explain 76 REST081/083/091 historical/current evidence boundary and how changed guides differ from unchanged guide/example bytes. No retroactive formal PASS.
- [ ] Obtain BA, QA and independent Tech Lead review of exact design; update .ept/docs/document_index.md and record hashes. No verifier code, historical report edits or ledger promotion.

## Related documentation

BA-DES-015; SA-DES-014 verification-and-delivery; WORK-021/022; FEATURE-015; DEV-065; BUG-SUB-123; TESTEXEC-065.

## Notes

Architect owns SA document. BA counterpart owns BA prose in a separate branch. QA and Tech Lead independently review the exact candidate.
