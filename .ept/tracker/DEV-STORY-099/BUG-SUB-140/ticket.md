---
id: BUG-SUB-140
type: bug_subtask
title: Honor reviewed historical DevOps successor in DEV099 workflow
status: In Progress
created: 2027-01-01
updated: 2027-01-01
priority: High
assignee: python-developer
reporter: tech-lead
time_spent_hours: 1.0
---

# BUG-SUB-140: Honor reviewed historical DevOps successor in DEV099 workflow

## Defect

DEV-STORY-099 cannot complete its approved deployment workflow with historical DEVOPS-056 Canceled and verified successor DEVOPS-057. Current AT-1 requires every DevOps child Closed, while the story Deployment DoD says a DEVOPS sub-task Closed and the later closure DoD says all sub-tasks Closed. Project Owner approved Q258 Option 1 for DEV099 and equivalent cases through a reviewed narrow rule. Keep Q257 six-story hold separate.

## Expected

A uniquely mapped, independently reviewed Closed successor may supply deployment evidence for one historical Canceled DevOps task. Other applicable children satisfy their own DoD. No target deployment or tenant effect is inferred from cancellation.

## Actual

Current AT-1 guard rejects DEV099 promotion because DEVOPS-056 remains Canceled, even when DEVOPS-057 becomes Closed with verified target evidence. Literal later all-subtasks-Closed text has no documented historical supersession exception.

## Acceptance criteria

- BA and Architect define exact DEV099 and equivalent-case predicate and revise affected DoD wording. QA independently reviews it before code changes are accepted.
- Preserve DEVOPS-056 Canceled and all historical evidence. Require one explicit same-parent canceled-to-Closed successor mapping, exact scope and target pin, DEVOPS evidence comment, and independent TL, QA and Architect approvals. A RelatesTo link alone grants no credit.
- AT-1 permits Deployment to Resolved only with a verified Closed successor, all other relevant children in required terminal states, no incoming Blocks, and successful target validation. Reject absent, multiple, active, unrelated or changed mappings and evidence. Preserve existing all-Closed path and Q257 hold.
- Align later Resolved to Closed criterion with same narrowly approved historical exception; do not waive other acceptance or production requirements.
- Developer implements isolated fix and negative tests; independent Tech Lead code review and QA verification pass. Full tracker tests and hosted validation pass at exact merged revision before any live status repair or child closure that could trigger AT-1.
- QUESTION-258 and DEVOPS-057 remain linked; DEV-STORY-099 stays Blocked until a separately reviewed restoration plan accounts for missing prior_status. No live Foundry claim.

## References

QUESTION-258 owner answer and Tech Lead comment 20270101-220916-@tech-lead; DEV-STORY-099 comment 20270101-220301-@tech-lead; DEVOPS-056, DEVOPS-057; .ept/docs/document_index.md.
