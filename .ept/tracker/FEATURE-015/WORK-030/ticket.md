---
id: WORK-030
type: workitem
title: Define Compute 065 scoped pilot business release acceptance
status: Closed
created: 2026-12-16
updated: 2026-12-16
priority: High
assignee: ba
reporter: ba
estimated_hours: 2
time_spent_hours: 1.5
---

# WORK-030: Compute 065 scoped pilot business release acceptance

## Scope
Amend BA-DES-015 for owner-approved Compute 065 pilot after parent pin 8680027 verification. QUESTION-251 records owner option 1.

## Acceptance criteria
- Given parent main pins reviewed Production 068 SHA 8680027, when Compute pilot starts, then only three reviewed Compute QA evidence files and one dedicated CI trigger change in skills; nine Compute guides/examples stay byte-identical.
- Given independent C01-C08 synthetic evidence, when QA assesses the Compute candidate, then each case is bound to the exact candidate and no live Foundry effect is claimed.
- Given full validation succeeds on protected dedicated ref exact SHA, when parent pin PR is reviewed and user merges, then parent main pins that SHA and rollback to 8680027 remains documented.
- Given other FEATURE-015 G1-G7 work remains open, when this pilot deploys, then no unrelated acceptance is promoted.

## Deliverables
BA-DES-015 scoped Compute release amendment and document_index entry. Independent exact-hash review and tracker evidence.

## Related documentation
BA-DES-015, SA-DES-014, FEATURE-015 QA procedure, QUESTION-251, DEV-STORY-065, TESTEXEC-071, DEVOPS-049 precedent.
