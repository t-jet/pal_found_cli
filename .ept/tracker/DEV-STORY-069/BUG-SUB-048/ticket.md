---
id: BUG-SUB-048
type: bug_subtask
title: Eleven non-Admin REST contract parts omit operation purpose
status: Closed
created: 2026-11-30
updated: 2026-11-30
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.5
---

# BUG-SUB-048: Eleven non-Admin REST contract parts omit operation purpose

## Description

## Defect
Eleven primary v2 REST contract pages outside Admin have empty Purpose and parameter meaning sections at frozen skills candidate a5a5d4bd0f990095e5b8aad639cd9590e1d13e26.
## Expected
SA-DES-014 section 2.2 requires purpose/lifecycle for every operation.
## Actual
Audit LogFile.content; Filesystem ResourceRole.add/remove; Language Models AnthropicModel.messages and OpenAiModel.embeddings; Orchestration Build.create, Schedule.get_affected_resources/pause/run/unpause, ScheduleVersion.schedule have empty sections.
## Reproduction
Enumerate 425 primary operation paths from maintainer/rest-contract-register.json; inspect each contract Purpose section. Exclude continuation -2.md pages.
## Test reference
TESTEXEC-063 and bounded 20-skill audit TESTEXEC-061. No live tenant execution.

## Acceptance Criteria

- [ ] TODO: Define acceptance criteria

## Related Documentation

TODO: Add links to related documentation

## Notes

TODO: Add any additional notes
