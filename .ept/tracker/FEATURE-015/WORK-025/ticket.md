---
id: WORK-025
type: workitem
title: Clarify REST delta case-author evidence
status: Closed
created: 2026-12-12
updated: 2026-12-12
priority: High
assignee: ba
reporter: ba
estimated_hours: 1.5
time_spent_hours: 1.5
---

# WORK-025: Clarify REST delta case-author evidence

## Scope
Correct BA-DES-015 current REST asset delta acceptance after DEV-065 found that REST085 lacks a bound formal case-author manifest. Architect artifact audit selected the accepted 071 attempt1 case manifest by digest, selected the 072 formal cases file, and found three byte-identical 074 copies with one canonical path. Changed accepted IDs without authoritative case-author evidence must fail closed until fresh reviewed case/QA evidence exists. Unchanged IDs remain under their existing historical/current comparison and are not blocked by this new rule. Preserve WORK-024 reviewed history.

## Acceptance criteria
- [x] Add a Given/When/Then failure and recovery criterion to BA-DES-015 section 5.1D for changed IDs with missing authoritative case-author mapping; prohibit register-author inference.
- [x] Match SA WORK-026 design and DEV-065 verifier acceptance, obtain QA/TL exact reviews, update document index and prepare clean docs successor.
- [x] No retroactive formal, G7 or 76-row PASS.

## Related documentation
- BA-DES-015 section 5.1D.
- SA-DES-014 verification-and-delivery WORK-023/026 sections.
- `.ept/docs/document_index.md`.
