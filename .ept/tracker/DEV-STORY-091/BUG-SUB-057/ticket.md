---
id: BUG-SUB-057
type: bug_subtask
title: Widgets dev-mode manifest contract points to unrelated lifecycle guide
status: Closed
created: 2026-11-30
updated: 2026-12-04
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.03
---

# BUG-SUB-057: Widgets dev-mode manifest contract points to unrelated lifecycle guide

## Description

## Defect

Severity: Medium. Affected candidate: `b9beea7f9840e04d80601649e30a0a8b8ecf3c92` (distributed tree remains byte-identical at local si5 `06a1303`); SDK `foundry-platform-sdk==1.101.0`. QA reference: TESTCASE-065 independent file review, T37 R13, operation `v2.widgets.DevModeSettingsV2.set_widget_set_manifest`.

## Reproduce

1. Open `.agents/skills/pal-found-dev/references/rest/contracts/v2/widgets/DevModeSettingsV2/set_widget_set_manifest.md`, SHA-256 `ecb991dfee35a1b22e2276aeca3c971b310355c80c51284bc5e4300e1e8c136a`.
2. Follow its `local widget development reference` link to `references/widgets/lifecycle.md`, SHA-256 `00eac073681eac1c27e8145fc075e7d277f23d672cf67c17a8f9013241c702dd`.
3. Search linked target and its widgets examples for `manifestVersion`, `devSettings`, `baseHref`, `inputSpec`.

## Expected and actual

Expected: local link named as the source of widget library API types for the dev-settings manifest explains the linked dev-mode manifest shape or points to the local DevModeSettingsV2 contract/model guidance. DEV-STORY-091 requires complete, locally navigable input/model meaning for each operation.

Actual: linked `widgets/lifecycle.md` explains the published widget build and `dist/.palantir/widgets.config.json`; it contains none of those four dev-mode manifest fields. The same contract later links `references/rest/v2/widgets/DevModeSettingsV2.md`, which does discuss dev-mode fields, but the earlier named reference sends a reader to the wrong workflow. The operation is Private Beta, and the SDK signature uses `manifest: typing.Any`, so the link is material to authoring the body.

## Scope and verification

Correct the contract's local attribution/target and any repeated incorrect local-background sentence. Keep published widget lifecycle guidance separate from dev-mode manifest guidance. QA will verify exact link target, field semantics and no regression in local navigation. No tenant call or credentials were used.

## Acceptance Criteria

- [ ] TODO: Define acceptance criteria

## Related Documentation

TODO: Add links to related documentation

## Notes

TODO: Add any additional notes
