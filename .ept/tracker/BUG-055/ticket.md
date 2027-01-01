---
id: BUG-055
type: bug
title: Tracker dev_story auto-skips Deployment after QA closure
status: Closed
affected_version: current-local-tracker
created: 2026-12-20
updated: 2026-12-25
priority: High
resolution: Done
assignee: python-developer
reporter: tech-lead
---

# Tracker dev_story status recovery defect

## Reproduction
DEV-STORY-099 was QA with TESTEXEC-089 active. After QA closed TESTEXEC-089 with 12/12 synthetic dimensions, tracker auto-set DEV-STORY-099 to Resolved although no release occurred. PM hold comment 20261220-141217. CLI workflow transitions dev_story Resolved lists In Progress, but workflow transitions dev_story In Progress exits 1 with ValidationError because In Progress is not a dev_story status. Resolved to Deployment is unavailable.

## Expected
Automatic QA closure should land at Deployment, preserving QA evidence. A story incorrectly already in Resolved needs documented safe recovery to Deployment before release, without a false production claim or bypassing active blockers.

## Acceptance criteria
- Identify root cause in tracker workflow/automatic transition behavior through supported source-code review; keep tracker interaction through CLI.
- Fix auto QA to Deployment and safe recovery for wrongly Resolved story, with regression tests for no DEVOPS child, DEVOPS child, active blocker and invalid target.
- Independent Tech Lead review and QA verification demonstrate exact CLI status/readback, preserve TESTEXEC-089 score and other story statuses.
- Do not claim production deployment or mutate Git release assets as part of tracker repair.

## Related documentation and tickets
QUESTION-256 and DEV-STORY-099; PM hold 20261220-141217; .ept/docs/document_index.md; tracker CLI dev_story type-info and workflow transition output.
