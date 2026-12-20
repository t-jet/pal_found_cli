---
id: BUG-SUB-133
type: bug_subtask
title: Phase 1 pipeline audit omits new guide pages and shifted URL
status: Closed
created: 2026-12-20
updated: 2026-12-20
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.75
---

# BUG-SUB-133: Phase 1 pipeline audit omits new guide pages and shifted URL

## Description

# Phase 1 audit register drift

## Reproduction
At exact skills commit 46aa9b9d178a93b7250f4eefabcd852a88c4cd12 with pinned SDK1.101/toon1.2/parser b9c5, run pytest -q tests/test_offline_topic_acceptance.py::test_offline_knowledge_audit_tracks_current_local_pages tests/test_offline_topic_acceptance.py::test_all_public_url_contexts_have_nonblocking_local_disposition. Both fail; full suite 744 passed, 3 failed.

## Expected
maintainer/offline-knowledge-audit.json enumerates current four new pipeline guide leaves and exact URL occurrence positions; preserve all prior dispositions and fail-closed coverage.

## Actual
Files set lacks python-libraries.md, advanced-python-transforms.md, spark-output-metadata.md and virtual-tables.md under pal-found-dev/references/pipelines. current_url_audit.occurrences still cites pal-found-dev/references/pipelines.md:73 for https://www.palantir.com/docs/foundry/building-pipelines/pipeline-types after three nav rows shifted it.

## Scope
Audit metadata correction only. Do not mark unrelated pending rows accepted. QA independently replays full existing audit checks on corrected exact candidate. TESTEXEC086–088 remain held for clean successor archive and predispatch.

## Acceptance Criteria

- [ ] TODO: Define acceptance criteria

## Related Documentation

TODO: Add links to related documentation

## Notes

TODO: Add any additional notes
