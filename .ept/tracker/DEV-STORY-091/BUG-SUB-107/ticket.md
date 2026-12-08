---
id: BUG-SUB-107
type: bug_subtask
title: Widget dev-mode manifest relies on external source for nested fields
status: In Progress
created: 2026-12-05
updated: 2026-12-05
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.04
---

# BUG-SUB-107: Widget dev-mode manifest relies on external source for nested fields

## Description

## Severity and candidate
High offline knowledge defect. Candidate `540d2ea41794d629b2de30267240252b8b0f6930`; SDK 1.101.0; DEV-STORY-091 owns v2.widgets.DevModeSettingsV2.set_widget_set_manifest. TESTEXEC-084 historical closure does not cover this newly identified full-URL dependency.
## Reproduce
Read `.agents/skills/pal-found-dev/references/rest/v2/widgets/DevModeSettingsV2.md:20-46` and its linked exact contract. Guide gives `manifestVersion`, `devSettings.baseHref`, `widgets`, optional `inputSpec`, but says nested fields follow two pinned GitHub files at lines 43-44. Exact contract calls `manifest` typing.Any and points to local widget lifecycle, which describes a separate published widget path. Fixture `examples/rest/091/v2/widgets/DevModeSettingsV2/invoke_set_widget_set_manifest.py` contains a single hard-coded synthetic nested object including id, name, type, entrypointJs/Css, parameters and events. It tests serialization but does not explain the complete nested field requirements or adaptation rules. Disable public internet and attempt to author a different valid widget manifest from local prose alone.
## Expected
DEV-STORY-091 acceptance requires complete local input/model meaning and independently selectable offline cases. Provide source-backed, locally navigable nested manifest field meaning, required/optional status and safe adaptation limits, or demonstrate with independent source review that existing local guidance suffices. Preserve Private Beta, typing.Any and no invented numeric limits. Recheck deterministic generated contract via DEV-STORY-069 owner if changed. Independent QA must retest offline-only reader behavior and URL dependency.
## Actual
Two GitHub source URLs at `DevModeSettingsV2.md:43-44` supply nested manifest definition unavailable in local prose. BUG-SUB-106 raw URL audit correctly marks both occurrences unreviewed and acceptance-blocking. No tenant call or secret used.
## References
BUG-SUB-106 URL inventory; prior BUG-SUB-057/059 fixed a wrong local link but did not establish nested field sufficiency; TESTEXEC-084 and TESTEXEC-072 as release evidence consumers.

## Acceptance Criteria

- [ ] TODO: Define acceptance criteria

## Related Documentation

TODO: Add links to related documentation

## Notes

TODO: Add any additional notes
