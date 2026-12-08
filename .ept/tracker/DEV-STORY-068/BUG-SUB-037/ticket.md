---
id: BUG-SUB-037
type: bug_subtask
title: Refresh production audit records after PR 6
status: Closed
created: 2026-11-29
updated: 2026-12-04
priority: High
assignee: python-developer
reporter: project-manager
time_spent_hours: 0.01
---

# BUG-SUB-037: Refresh production audit records after PR 6

## Observed

Validate skills job 141469128676 in run 46302108564 at merged skills integration 2d65c9c failed T35 source evidence, the guide inventory digest, and the URL context position checks. GitHub used Ubuntu and the pinned CLI parser. The other 8,920 tests passed.

## Acceptance criteria

- Record exact Git blob hashes and line counts for the changed production guides and correct all five monitoring URL positions.
- Retain prior review history and tie the scoped source-change verdict to the reviewed commit.
- Limit the correction to metadata and retain existing URL dispositions.
- Independently review the exact correction and verify all three failed tests pass. Verify the corrected integration CI before closure.

## Related documentation

SA-DES-014 verification and delivery, G1/G2/G7. BA-DES-015 T35 and J10. TESTEXEC-073, BUG-SUB-036, and GitHub PR #6.
