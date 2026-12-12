---
id: WORK-019
type: workitem
title: Revise independent offline reader QA procedure and active tickets
status: Closed
created: 2026-12-12
updated: 2026-12-12
priority: High
assignee: qa-engineer
reporter: qa-engineer
estimated_hours: 6
time_spent_hours: 1.5
---

# Revise independent offline reader QA procedure and active tickets

## Scope

Apply the Project Owner direction in FEATURE-015 comment `20261212-160836-@project-manager` to active QA reader procedures and tickets. Preserve historical attempts and exact evidence. BA and SA own their design documents; QA owns the QA procedure and QA ticket instructions/comments.

## Acceptance criteria

- [x] Deliverable: revised QA reader procedure under `.ept/docs/deliverables/qa`. A fresh role-neutral reader receives only supplied materials and existing knowledge, is instructed to avoid internet access, and stops with actionable questions when blocked. QA evaluates completed tasks first and checks blockers for missing Palantir-specific guidance.
- [x] Correct active TESTEXEC and BUG-SUB reader instructions. Task completion and useful blocked-task diagnosis are primary evidence; observable tool/activity checks are optional corroboration where available. Keep source fidelity, candidate binding, private oracle separation and historical result limits explicit.
- [x] Record the synthetic embeddings pilot as scoped evidence only. No live tenant claim or legacy model run. Obtain independent BA, Architect and Tech Lead review and coordinate document-index integration with Architect.

## References

- FEATURE-015 owner direction `20261212-160836-@project-manager`.
- BA-DES-015 sections 5.1/5.1B, SA-DES-014 verification, WORK-017 QA procedure, QUESTION-225/249 decisions.

## Notes

- Estimated effort: 6 hours. Existing WORK-017 is Closed and remains the historical approved procedure until this successor receives required review.
