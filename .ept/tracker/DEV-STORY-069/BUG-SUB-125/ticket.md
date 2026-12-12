---
id: BUG-SUB-125
type: bug_subtask
title: Widget authoring register retains two stale guide digests
status: Closed
created: 2026-12-12
updated: 2026-12-12
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.05
---

# BUG-SUB-125: Widget authoring register retains two stale guide digests

## Description

# Widget authoring register retains two stale guide digests

## Severity and candidate

High provenance defect under DEV-STORY-069 shared catalog/register ownership. Exact skills candidate f1f212a1a22a3611e438ea1abc252e4452367ee9; SDK 1.101.0. Maintainer register at that commit SHA-256 349a440df371abe617e6ff62cca50e543f299548c4f6543f8fa99c87c348c140.

## Reproduce

Read f1f212a1:maintainer/rest-domain-authoring-register.json with git -C pal_found_cli_skills show, selecting v2.widgets.DevModeSettingsV2.enable and v2.widgets.DevModeSettingsV2.set_widget_set_manifest. Both behavior_sha256 values are aea38b9e4dcdefbd4245cc907579e99c4da246370645d25fe8de397f4a9d3c46. Hash the exact f1f212a1 guide Git blob at .agents/skills/pal-found-dev/references/rest/v2/widgets/DevModeSettingsV2.md. Its SHA-256 is c4f9e429715d1631160ef37817427ad579af7aeb4e4b93705fb792759eac0e81. Architect confirmed corrected source meaning for both bindings in BUG-SUB-124 comment 20261212-212145-@architect.

## Expected

Current candidate register points both operation behavior fields to the exact corrected current guide digest. Preserve example paths/hashes, source SDK identity, 423 other operation rows, global anchor and historical acceptance reports. Independent review proves scoped pointer correction and release verifier rejects stale hashes.

## Actual

Both rows still point to the historical guide digest. The current guide is corrected and source-reviewed, but the register would not bind it for formal acceptance. BUG-SUB-124 reader packet may run; formal operation promotion remains held. No historical TESTEXEC-084 result changes.

## Acceptance criteria

- [ ] Reanchor exactly the two DevModeSettingsV2 behavior_sha256 values against the corrected guide Git blob on a coherent candidate; preserve all other row values.
- [ ] Independently review exact register diff, guide and both example continuity.
- [ ] Focused verifier and negative stale-pointer control pass with candidate and artifact hashes recorded.
- [ ] DEV-065 and TESTEXEC-065 consume reviewed current pointers only after independent QA evidence; no retroactive formal PASS.

## Test execution reference

TESTEXEC-065 comments 20261212-212851-@architect and 20261212-212706-@qa-engineer; BUG-SUB-124 corrected guide and pending reader.

## Acceptance Criteria

- [ ] TODO: Define acceptance criteria

## Related Documentation

TODO: Add links to related documentation

## Notes

TODO: Add any additional notes
