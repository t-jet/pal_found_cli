---
id: BUG-SUB-036
type: bug_subtask
title: Correct production freshness deadline after an empty commit
status: Closed
created: 2026-11-28
updated: 2026-12-04
priority: High
assignee: python-developer
reporter: project-manager
time_spent_hours: 0.009
---

# BUG-SUB-036: Correct production freshness deadline after an empty commit

## Observed

TESTCASE-073 review found the monitoring guide still checks for a threshold failure near 10:00 UTC after an empty commit at 09:58 UTC reset its 60-minute timer.

## Expected and acceptance criteria

- At 10:00 UTC, two minutes have elapsed since the last update. With no later commit, the threshold is 10:58 UTC.
- Business rows from 09:00 UTC remain 60 minutes old. Verify their timestamps or content separately.
- Show a recovery commit after the threshold. Verify local navigation and have an independent reviewer approve the exact correction.
- Run TESTCASE-073 P04, including its negative control, and retain observed results before closure.

## Related documentation

BA-DES-015 BD-015-07 and journey J10. SA-DES-014 verification and delivery, journey J10. DEV-STORY-068 and TESTCASE-073.
