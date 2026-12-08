---
id: BUG-SUB-059
type: bug_subtask
title: Core REST renderer emits wrong dev-mode widget manifest source link
status: Closed
created: 2026-11-30
updated: 2026-12-01
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.18
---

# BUG-SUB-059: Core REST renderer emits wrong dev-mode widget manifest source link

## Description

## Defect and ownership

Severity: Medium. Affected current integrated candidate: `06a1303` distributed skills tree, byte-identical to b9 guide pages. Frozen SDK `foundry-platform-sdk==1.101.0`. This is the Core069 renderer remediation required by BUG-SUB-057 and Tech Lead ownership ruling `20261130-193731-@tech-lead`; Domain091 retains behavior/example and QA retest responsibility.

## Reproduce

1. Inspect `scripts/offline_rest_catalog.py` `_OFFLINE_SOURCE_CONTEXT` and `offline_source_references` rendering at line 1131 in current si5. The `github.com/palantir/osdk-ts` context maps to `references/widgets/lifecycle.md`.
2. Regenerate or inspect `.agents/skills/pal-found-dev/references/rest/contracts/v2/widgets/DevModeSettingsV2/set_widget_set_manifest.md` (b9 page SHA-256 `ecb991dfee35a1b22e2276aeca3c971b310355c80c51284bc5e4300e1e8c136a`). It emits `local widget development reference` as the source of dev settings manifest API types and repeats the wrong target in local background.
3. Follow the link to `references/widgets/lifecycle.md` (SHA-256 `00eac073681eac1c27e8145fc075e7d277f23d672cf67c17a8f9013241c702dd`): it describes published widget library packaging and contains none of `manifestVersion`, `devSettings`, `baseHref`, `inputSpec`.

## Expected and actual

Expected: generated contract local citations lead to the correct dev-mode manifest shape, including its Private Beta and `manifest: typing.Any` limits, and remain correct after deterministic regeneration. SA-DES-014 §2.2 and DEV-STORY-069 require locally navigable model meaning for all 425 operations.

Actual: generator maps a dev-mode manifest context to a published widget lifecycle page, so a contract-only edit will be overwritten. The related REST resource guide contains relevant dev-mode field discussion but the generated attribution misdirects readers.

## Fix and QA verification

Core069 developer owns source-backed mapping/render correction and deterministic regeneration of the affected contract. Verify unchanged unrelated contracts and 425-operation register continuity. Domain091 developer supplies dev-mode meaning and checks behavior/example links. QA independently retests link target, all four fields, regeneration repeatability and semantic reader answer. No live tenant call or credential is involved.

## Acceptance Criteria

- [x] Generated dev-mode manifest contract links to the local DevModeSettingsV2 guide and keeps published-widget lifecycle guidance separate.
- [x] Local target explains manifestVersion, devSettings, baseHref, widgets, optional inputSpec, Private Beta, and typing.Any limits.
- [x] Two seeded regenerations match and retain 425 operation IDs without unrelated contract changes.

## Related Documentation

SA-DES-014 §2.2 (`.ept/docs/deliverables/architecture/SA-DES-014-offline-development-knowledge/rest-and-sources.md`); DEV-STORY-069; TESTCASE-065; BUG-SUB-057.

## Notes

QA evidence: comment `20261201-021031-@qa-engineer`. Formal TESTEXEC-063 and release integration remain separate.
