---
id: BUG-SUB-137
type: bug_subtask
title: Q256 resolution auto-skips Deployment while DEV099 blocker remains
status: Closed
created: 2026-12-25
updated: 2027-01-01
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 1.0
---

# Defect

## Severity and version
High. Parent main 3a721ffefac082b7e58d0273f11c594591cef408, merged tracker CLI.

## Steps to reproduce
1. With DEV-STORY-099 Blocked, pending prior_status Deployment, Q256 In Progress and LINK-02886 Blocks still active, resolve Q256 through documented CLI status update. Authorized Tech Lead command exited 0 on 2026-12-25.
2. Before removing LINK-02886, run tracker CLI get DEV-STORY-099, link list DEV-STORY-099, and comment get for system comments 20261225-184055 and 20261225-184056.

## Expected
One-stage restoration to Deployment only when blocker cleanup is permitted. Preserve active blocker semantics, QA evidence and release-pending status; never show premature production deployment.

## Actual
DEV-STORY-099 became Deployment then Resolved in consecutive system comments 184055 and 184056 while LINK-02886 Blocks and LINK-02887 Question remained. CLI get showed Resolved with no prior_status. Q256 remained Resolved. No production deployment occurred.

## Acceptance criteria
- Identify and document second automatic transition root cause through supported source review; preserve BUG-055 closed history.
- Correct question resolution and blocker cleanup so DEV-STORY-099 does not skip Deployment or claim deployment while blocker remains. Provide supported recovery for current live anomalous state before removing LINK-02886.
- Test isolated CLI sequence with Q256 resolution before link removal, normal link removal after, no DEVOPS completion, repeat/invalid operation rejection, unchanged QA children and unrelated story statuses.
- Obtain independent Tech Lead review and QA live CLI readback of current Blocked/Deployment progression before Q256 closure. Do not change release assets or claim live Foundry effect.

## Evidence
Q256 answer 20261225-184051 and anomaly 20261225-184126; QA independent CLI witness; BUG-055 Closed with recovery audit 20261225-183729 and QA closure 20261225-183958. TESTCASE-090 and TESTEXEC-089 stayed Closed; DEVOPS-056 stayed Canceled. Stop Q256 link removal or closure pending reviewed fix and fresh controlled readback.
