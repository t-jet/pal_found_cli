---
id: BUG-SUB-062
type: bug_subtask
title: Offline knowledge audit retains stale Ontology page hashes
status: Closed
created: 2026-11-30
updated: 2026-11-30
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.25
---

# BUG-SUB-062: Offline knowledge audit retains stale Ontology page hashes

## Description

# Stale Ontology page hashes in offline knowledge audit

## Severity and candidate

High; skills integration `8a54b33f443820e039294d6ad721ca3d12b55acf` (si9). DEV-STORY-061 owns hand-maintained `maintainer/offline-knowledge-audit.json`. QA observed defect while reconciling TESTCASE-065; DEV-STORY-070 depends on same 20-skill audit.

## Reproduction

Run `E:/learn/GenAI_Foundations_DA/git/foundry_cli/.venv/Scripts/python.exe -m pytest -q tests/test_offline_topic_acceptance.py` from clean si9. Seven tests pass; `test_offline_knowledge_audit_tracks_current_local_pages` fails at `pal-found-ontologies/references/inputs.md: stale offline audit hash`. Directly compare all audit rows against `.agents/skills` bytes: exactly two hashes stale.

## Expected

Audit metadata must bind current approved page bytes and line counts while preserving owner, disposition, review status, historical evidence and uncertain semantic outcomes. All eight focused tests pass after correction. Require independent Tech Lead review and QA retest.

## Actual

`inputs.md`: recorded SHA-256 `c5f73c722455732d03eec407941233f770bd20e1a489080cb56140bf0bd05b3b`, current `5f9130ef3cd4ece82d033417790aa8dcbc1b2171bb1e3d6aecb091da5dedb8ab`; recorded lines 35, current 50. `ontology-object-set.md`: recorded `852ec634fcc61677dc0f9dcafa722d5b9941d2659162d59034272b1c71cb172f`, current `aa5464100bdb936145345b34b319eac0ff86f8ece3dbad13aa16ef31a0f1057b`; line count remains 80.

## Fix scope

Update two `sha256` values and one `lines` value only in hand-maintained audit. Keep historical review and UNCERTAIN dispositions. QA-owned `expected.json` five-row rebind is separate commit `afb2b6a`; do not overwrite it. Link TESTCASE-065 and DEV-STORY-070. No tenant run or reader approval is claimed.

## Acceptance Criteria

- [ ] TODO: Define acceptance criteria

## Related Documentation

TODO: Add links to related documentation

## Notes

TODO: Add any additional notes
