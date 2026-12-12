---
id: BUG-SUB-124
type: bug_subtask
title: Vite widget inputSpec guide overstates discovered write authorizations
status: Closed
created: 2026-12-12
updated: 2026-12-12
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.05
---

# BUG-SUB-124: Vite widget inputSpec guide overstates discovered write authorizations

## Description

# Vite widget inputSpec guide overstates discovered write authorizations

## Severity and affected candidate

High source-fidelity defect in DEV-STORY-091. Candidate 98c8bc6289009b0353753af6f8a8ebe33f36765c; SDK 1.101.0; shared guide .agents/skills/pal-found-dev/references/rest/v2/widgets/DevModeSettingsV2.md SHA-256 9ac543bc0a6e2f3bd8e6f39b211cae34c4088fd9115bae6178b9cb8a5951b539. Both v2.widgets.DevModeSettingsV2.enable and v2.widgets.DevModeSettingsV2.set_widget_set_manifest bind this guide.

## Reproduce

1. Read the candidate guide with git -C pal_found_cli_skills show 98c8bc6289009b0353753af6f8a8ebe33f36765c:.agents/skills/pal-found-dev/references/rest/v2/widgets/DevModeSettingsV2.md, lines 57-63. The text says project resources can yield discovered read, requiredRead and write marking constraints.
2. Compare pinned osdk-ts 6b9b2c0 getWidgetSetInputSpec.ts lines 62-75 and ResourcesJson.ts lines 15-24, as independently source-reviewed in TESTEXEC-065 comment 20261212-211301-@architect. Those Vite discovery paths copy and accept only read and requiredRead.
3. Compare pinned widget.api manifest.ts lines 139-151. Its general authorization type permits write, but that does not make Vite resource discovery emit write.

## Expected

Guide states Vite-discovered resource constraints as read and requiredRead only. It may separately describe the broader manifest authorization capability to carry write where supported and source-grounded. Preserve Private Beta and SDK Any boundaries. Independent source review confirms corrected exact bytes, followed by candidate-bound QA reader/scorer evidence for the two affected formal operation bindings.

## Actual

Guide attributes write to the Vite-derived discovered authorizations. The pinned producer does not derive it. Architect marked both current guide bindings source HOLD in TESTEXEC-065 20261212-211301-@architect and DEV-065 20261212-211311-@architect. Historical REST091 examples are unchanged and prior TESTEXEC-084 remains Closed; this new finding does not change its historical result. No live tenant effect tested.

## Acceptance criteria

- [ ] Correct only the Vite discovery attribution and retain separately supported general write capability.
- [ ] Independent source and technical review bind exact corrected guide bytes and both operation IDs.
- [ ] QA verifies the corrected local meaning with fresh candidate-specific role-neutral reader/scorer evidence under the reviewed general REST formal procedure.
- [ ] Integrated TESTEXEC-065/DEV-065 evidence and guide pointers are rechecked before formal promotion. Preserve historical reports and ledger rows.

## Test execution reference

TESTEXEC-065 current-source review 20261212-211301-@architect; historical TESTEXEC-084 is archive only.

## Acceptance Criteria

- [ ] TODO: Define acceptance criteria

## Related Documentation

TODO: Add links to related documentation

## Notes

TODO: Add any additional notes
