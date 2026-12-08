---
id: BUG-SUB-043
type: bug_subtask
title: Pipelines overview links to obsolete official pipeline-types URL
status: Closed
created: 2026-11-30
updated: 2026-11-30
priority: Low
assignee: python-developer
reporter: qa-engineer
component: skills
time_spent_hours: 0.4
---

# BUG-SUB-043: Pipelines overview links to obsolete official pipeline-types URL

## Description

# Broken official source link

## Severity and version
Low. Candidate a5a5d4b; pal-found-dev/references/pipelines.md SHA-256 0127579f50191ab5899b8948875ae5d2fece3ce8613e815e89f5059f1286ea55.

## Reproduce
Open .agents/skills/pal-found-dev/references/pipelines.md in the isolated skills candidate. Follow the Optional provenance link labeled pipeline types: https://www.palantir.com/docs/foundry/building-pipelines/types-of-pipelines . A GET returns HTTP 200 with final URL https://www.palantir.com/docs/404 .

## Expected
Source attribution resolves to the official pipeline types page, currently https://www.palantir.com/docs/foundry/building-pipelines/pipeline-types .

## Actual
The link resolves to the Palantir 404 page. Local pipeline guidance and internal navigation remain accessible.

## Test reference
DEV-STORY-062 bounded independent overview review; TESTEXEC-062 is already Closed and must remain archived. Recheck exact link and page hash after correction.

## Acceptance Criteria

- [ ] TODO: Define acceptance criteria

## Related Documentation

TODO: Add links to related documentation

## Notes

TODO: Add any additional notes
