---
id: BUG-SUB-047
type: bug_subtask
title: Six v2 Admin REST contract parts omit operation purpose
status: Closed
created: 2026-11-30
updated: 2026-11-30
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.75
---

# BUG-SUB-047: Six v2 Admin REST contract parts omit operation purpose

## Description

## Defect
Six v2 Admin structural contract pages have empty Purpose and parameter meaning sections at skills candidate a5a5d4bd0f990095e5b8aad639cd9590e1d13e26.
## Expected
SA-DES-014 section 2.2 requires purpose and lifecycle for every operation.
## Actual
GroupMember.add/remove, MarkingMember.add/remove, User.get_current/profile_picture contain empty purpose sections.
## Reproduction
Read exact files under .agents/skills/pal-found-dev/references/rest/contracts/v2/admin/ and compare section content to SDK 1.101.0 source and domain behavior pages.
## Test reference
TESTEXEC-063, bounded source audit at TESTEXEC-061. No live tenant execution.

## Acceptance Criteria

- [ ] TODO: Define acceptance criteria

## Related Documentation

TODO: Add links to related documentation

## Notes

TODO: Add any additional notes
