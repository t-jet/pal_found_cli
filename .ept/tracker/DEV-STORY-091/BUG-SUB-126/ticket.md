---
id: BUG-SUB-126
type: bug_subtask
title: Widget dev manifest guide leaves discovered authorization nesting implicit
status: Closed
created: 2026-12-12
updated: 2026-12-12
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.5
---

# BUG-SUB-126: Widget dev manifest guide leaves discovered authorization nesting implicit

## Description

# Widget dev manifest guide leaves discovered authorization nesting implicit

## Severity and candidate

High local-meaning gap for v2.widgets.DevModeSettingsV2.set_widget_set_manifest in DEV-STORY-091. Candidate f1f212a1a22a3611e438ea1abc252e4452367ee9; SDK 1.101.0; shared DevModeSettingsV2 guide SHA-256 c4f9e429715d1631160ef37817427ad579af7aeb4e4b93705fb792759eac0e81. BUG-SUB-124 corrected the separate Vite write-attribution claim and received independent source PASS.

## Reproduce

1. Read the candidate guide at .agents/skills/pal-found-dev/references/rest/v2/widgets/DevModeSettingsV2.md lines 57-65. It names devSettings.inputSpec.discovered, then says It can also include authorizations. It does not show the literal nested authorizations path or a nonempty authorization manifest example. The local SDK fixture invoke_set_widget_set_manifest.py has discovered.sdks but no authorizations.
2. Compare pinned osdk-ts 6b9b2c0 widget.api manifest.ts lines 112-145 and Vite getWidgetSetInputSpec.ts lines 26-39. Both put authorizations inside inputSpec.discovered.
3. Run the previously frozen role-neutral offline task, public task SHA-256 b21bafd92787e3aa68794dfc3a9614b912a29d966a1d93e01740b80d632c474e, on exact f1f skill snapshot. The preserved answer preview.md SHA-256 e1c6378cf5f204b94c22d367f449d449635a632ebd6693856b85764c536cbd90 puts authorizations beside discovered. Independent Architect score review TESTEXEC-065 20261212-213849-@architect confirms set manifest 4/6 FAIL_SCOPED. This reader error is evidence of a possible usability gap, not proof that guide wording caused it. No fake transport or live tenant execution occurred.

## Expected

Local guide states the exact path devSettings.inputSpec.discovered.authorizations and shows one source-backed synthetic nonempty read/requiredRead manifest fragment, with write distinguished as a separately supplied broader-type capability. The full guide and contract remain navigable offline, preserving Private Beta, SDK Any, source silence on limits and historical examples. Independent source/technical review and a fresh reader retest confirm usable guidance without private answer cues.

## Actual

Nesting is only implicit in prose. The sole local fixture shows sdks but omits authorizations, so no complete local nonempty example checks that shape. The first independent reader authored inputSpec.authorizations, which conflicts with pinned source. A server rejection is not claimed.

## Acceptance criteria

- [ ] Add exact discovered.authorizations path and one adaptable synthetic nonempty read/requiredRead example or equivalent unambiguous local shape; preserve supported general write distinction.
- [ ] Independent source and technical review bind exact corrected guide/fixture bytes and both shared-guide operation IDs.
- [ ] QA freezes a new public task/skill candidate and scores a fresh independent role-neutral reader; preserve the failed f1f answer and score unchanged.
- [ ] Reanchor current register/adapter guide pointers separately, including BUG-SUB-125, before formal credit. No retroactive TESTEXEC-084, operation or G7 PASS.

## Test execution reference

TESTEXEC-065 20261212-213419-@qa-engineer and 20261212-213849-@architect. BUG-SUB-124 20261212-213410-@qa-engineer.

## Acceptance Criteria

- [ ] TODO: Define acceptance criteria

## Related Documentation

TODO: Add links to related documentation

## Notes

TODO: Add any additional notes
