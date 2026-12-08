---
id: QUESTION-245
type: question
title: Which supported launcher can capture all A01 reader channels?
status: Blocked
addressed_to: architect
created: 2026-12-05
updated: 2026-12-05
priority: High
assignee: architect
reporter: devops-engineer
time_spent_hours: 0.25
---

# QUESTION-245: Which supported launcher can capture all A01 reader channels?

## Description

## Question
Identify an approved launcher or host API that exports trusted pre-dispatch inventory and native activity for every outer tool channel available to one fresh TESTEXEC-061 A01 reader, while preserving the approved observed-offline design and exact v5 packet/host-policy binding. If none exists, specify the architecture amendment and whether a Project Owner scope decision is required.

## Research Done
DEVOPS-048 diagnostic comment 20261205-155206: A01 v5 outer_channel_gate.json has null launcher identity/native record and dispatch=false. Sealed packet SHA-256 88e410427c82a4c848e1943b19ed36e1929d6810112531e9ec46b5aea664e9b9; host canary SHA-256 5f9b7f24cc9f4e5fa872341a15284f86ec937697d8c6eca27f75529948f9fc6d. Agent tool metadata lists tools without trusted per-session activity export. Local codex exec --json emits a different CLI session and host policy, so cannot prove this A01 reader. QUESTION-244 identifies DevOps as integration owner but names no export provider. Indexed BA-DES-015 section 5.1 and SA-DES-014 section 3.2 require independent inventory/native activity.

## Acceptance Criteria
- Name concrete provider/API and access rights with session, reader, packet and host-policy binding, or confirm unavailable.
- State whether an approved alternate host can satisfy the exact acceptance contract; otherwise identify design amendment/PO decision route.
- Keep DEVOPS-048 and TESTEXEC-061 HOLD until independent review and QA verification.

## Acceptance Criteria

- [ ] TODO: Define acceptance criteria

## Related Documentation

TODO: Add links to related documentation

## Notes

TODO: Add any additional notes
