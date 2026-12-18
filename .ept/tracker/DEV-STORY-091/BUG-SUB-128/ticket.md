---
id: BUG-SUB-128
type: bug_subtask
title: Widget pinned source fragments omit authorization lines
status: Closed
created: 2026-12-16
updated: 2026-12-16
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.03
---

# BUG-SUB-128: Widget pinned source fragments omit authorization lines

## Description

# Widget source link ranges omit cited authorization fields

## Severity and affected candidate
Medium citation provenance defect in DEV-STORY-091. Skills candidate `ab459c8459367b802c53bcf6ef4eebc5307fda57`, SDK 1.101.0; `.agents/skills/pal-found-dev/references/rest/v2/widgets/DevModeSettingsV2.md` SHA-256 `5bcfd1a51452e2b738b3778153c85e50d6deb7e5db7af4f003865a5dda57f9ba`. Both Widget DevModeSettingsV2 operation bindings share this guide.

## Reproduce
1. Read guide lines 79-83. Line 80 cites pinned `getWidgetSetInputSpec.ts#L62-L75` for Vite copying `read` and `requiredRead` and omitting `write`. The decisive assignment is upstream lines 68-80, after cited fragment ends.
2. Line 81 cites pinned `manifest.ts#L139-L151` for optional general `write` support and CNF marking constraints. Those definitions are upstream lines 150-162, after cited fragment ends.
3. QA transient GET of exact pinned raw paths returned 200 and SHA-256 `293d5870536ff4648fdbe5a5ceab3e23c4adc8b266cd7597902661450883424b` (3,038 bytes) and `9cf5fcb8bcebae84651e3926dcdc9fa92c885aa7b2f3f55b3724deab2b70fa48` (4,576 bytes). No raw pages retained. TESTCASE-065 comment `20261216-110925-@qa-engineer` contains review details.

## Expected
Each pinned source fragment includes lines establishing its adjacent guide claim: first through line 80, second through line 162. Keep local explanation, source paths, and separate Vite versus general manifest meanings. Independently review exact corrected guide bytes and update any affected guide digest bindings before audit acceptance.

## Actual
Both links open the correct pinned source file but highlight ranges that omit the cited fields. Local offline instructions remain readable; source provenance check is incomplete. Keep two audit URL rows PENDING until corrected and reviewed. No formal case credit or historical verdict changes.

## Test execution reference
TESTCASE-065 `20261216-110925-@qa-engineer`; QUESTION-202 and TESTEXEC-065 remain separate formal gates.

## Acceptance Criteria

- [x] Correct both pinned source fragments to include cited authorization fields.
- [x] Independently review exact guide bytes and affected register hashes.
- [x] QA rechecks both audit URL rows against corrected candidate; prior decisions remain unchanged.

## Related Documentation

- TESTCASE-065 source review and Q202 audit register.
- TESTEXEC-065 integrated offline acceptance remains a separate gate.

## Notes

- Scoped citation fix. No formal case credit or historical verdict changes.
