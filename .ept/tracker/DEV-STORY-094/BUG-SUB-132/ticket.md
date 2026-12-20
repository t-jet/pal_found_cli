---
id: BUG-SUB-132
type: bug_subtask
title: Phase 1 pipeline navigation omits three new guides
status: Closed
created: 2026-12-20
updated: 2026-12-20
priority: High
assignee: python-developer
reporter: qa-engineer
estimated_hours: 2
time_spent_hours: 0.8
---

# BUG-SUB-132: Pipeline navigation omits three guides

## Defect and reproduction
At skills commit a63903ca5, references/pipelines.md links only T38. Reviewed T39, T41 and T40 leaves exist but have no inbound pipeline route. Architect FEATURE-015 comment 20261220-122717 verifies the gap; 14 prior focused checks passed because they did not assert route completeness.

## Acceptance criteria
- Add inbound links for advanced-python-transforms.md, spark-output-metadata.md and virtual-tables.md in the sole-owned pipelines.md navigation.
- Preserve T38 and all old links, guide bytes and test bytes.
- Verify exact targets, copied-skill local links and focused tests, with independent Architect and QA review.
- Keep private QA scoring and live publication outside this correction.

## Related documentation
DESIGN-085/086/087; BA-DES-015; SA-DES-014; QA WORK-043; parent design PR #16.
