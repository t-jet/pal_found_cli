---
id: QUESTION-256
type: question
title: Restore DEV-STORY-099 Deployment after automatic QA-to-Resolved jump
status: Closed
addressed_to: tech-lead
created: 2026-12-20
updated: 2027-01-01
priority: High
assignee: tech-lead
reporter: tech-lead
---

# Status recovery question

## Research done
- TESTEXEC-089 Closed after independently reviewed 12/12 synthetic dimensions. PM comment 20261220-141217 records no deployment or skills pin at that checkpoint.
- CLI dev_story type-info defines QA to Deployment to Resolved. Current Resolved transition list omits Deployment and lists In Progress, which is not a dev_story status. The attempted workflow transitions dev_story In Progress returned ValidationError exit 1.
- DEV-STORY-099 is Blocked by this active question with prior_status Resolved. Clearing the link restores that prior status. No direct tracker-storage operation is permitted.
- Search for QA-to-Resolved questions found only this ticket. Read parent story and related documentation index. No Git or QA result change is needed for status repair.

## Question
What supported tracker CLI workflow repair restores DEV-STORY-099 Deployment while retaining QA sign-off and making no production claim?

## Acceptance criteria
- Document root cause of automatic QA-to-Resolved jump and exact supported correction.
- While DEV-STORY-099 remains Blocked and LINK-02886 active, a reviewed CLI repair atomically changes only its pending prior_status from Resolved to Deployment; CLI readback confirms pending target, unchanged current Blocked status and unchanged QA children.
- Addressee documents answer and moves this question to Resolved. Remove its Blocks link through CLI; automatic restore returns DEV-STORY-099 to Deployment. Verify final CLI readback and comment before this question moves to Closed.
- Preserve release pending; no Closed or production deployment claim before actual publication.

## Related documentation
DEV-STORY-099 PM hold 20261220-141217; TESTEXEC-089 QA sign-off 20261220-141052; BUG-055; .ept/docs/document_index.md; tracker CLI dev_story type-info and workflow transition output.

## Scope
No Git, QA score or release mutation.
