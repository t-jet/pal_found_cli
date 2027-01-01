---
id: BUG-SUB-139
type: bug_subtask
title: Stale tracker CLI regresses DEV099 Deployment after reviewed recovery
status: Closed
created: 2027-01-01
updated: 2027-01-01
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.5
---

# BUG-SUB-139: Stale tracker CLI regresses DEV099 Deployment

## Defect
High severity. Parent main 9d12305a recovery path restored DEV-STORY-099 to Deployment. At 2027-01-01 21:22:00, the operator moved BUG-SUB-137 to Resolved through the stale shared-checkout CLI. Its older automatic transition changed DEV-STORY-099 to Resolved in the same second. DEVOPS-056 remains Canceled; no production deployment occurred.

## Reproduction and evidence
1. Audited absolute merged CLI restored stable Deployment; QA witness: BUG-SUB-137 comment 20270101-212003-@qa-engineer.
2. QUESTION-256 Closed at 21:21:03.
3. Stale CLI updated BUG-SUB-137 at 21:22:00.
4. Supported CLI get DEV-STORY-099 and system comment 20270101-212200-@system show false Resolved.

Expected: DEV-STORY-099 stays Deployment until its own deployment DoD passes. Actual: automatic transition marked Resolved without deployment.

## Acceptance criteria
- Identify executable and module provenance and automatic transition trigger from supported evidence.
- Review one-use recovery for exact current Resolved state; preserve Q256 Closed, QA child history, links and unrelated tickets.
- Isolated regression covers exact CLI success, repeat denial, changed state, review and engine failures; independent Tech Lead and QA review.
- After user merges the reviewed PR, perform exact merged readback and controlled live recovery with QA witness. Do not claim production; DEV099 terminal closure is separate.

## Related material
BUG-SUB-137 QA closure 20270101-212714-@qa-engineer; QUESTION-256 closure 20270101-212103-@tech-lead; BUG-SUB-139 Tech Lead design 20270101-212914-@tech-lead; .ept/docs/document_index.md.
