---
id: DEV-STORY-100
type: dev_story
title: Offline Functions TSv1 unit testing
status: Closed
feature_request: FEATURE-015
epic: EPIC-015
created: 2026-12-20
updated: 2026-12-20
priority: High
resolution: Done
assignee: python-developer
reporter: ba
component: skills
story_points: 2
release_notes: Functions TSv1 Jest and Checks offline guide recovery
---

# Offline Functions TSv1 unit testing

## Scope

T15, owner FEATURE-015 comment `20261218-122319-@project-manager`; WORK-045 Architect `20261220-133327` and QA `20261220-133240`. Remediate TSv1 unit-test setup gap historically owned by closed DEV-STORY-064, without changing its accepted pilot. Keep TypeScript v1 distinct from v2 and transform pytest.

Official source: `https://www.palantir.com/docs/foundry/functions/unit-test-getting-started` (response SHA-256 `70dea737c9e7893ca53e96ea814bcf3b62f54e5c8aab0e33a31c6ab898fe7f1e`). Published `references/ontology/functions.md` SHA-256 `cfba370bb9d14be11483c49302bd34a7733be7a1f50ea9a65afadaf37897052c`. WORK-045 comments `20261220-133130-@ba` and `20261220-133148-@ba` hold retrieval and anchor metadata.

## Acceptance criteria

- Given prepared TSv1 Functions repository and synthetic test with an available Jest runtime, when reader writes and runs the test in that runtime, then reader uses supported setup and identifies the expected assertion/result.
- Given a failed local test or unavailable runtime, when reader diagnoses it, then reader distinguishes the local Jest result or missing prerequisite from Foundry's Test and Commit Checks and selects bounded recovery without claiming a deployed function.
- Independent same-body source review and role-neutral QA bind exact guide bytes; no live tenant effect credit.

## Planning

Candidate 2 points; groom for one sprint with required DESIGN, DEV, UNITTEST, CODEREVIEW, TESTCASE, TESTEXEC and DEVOPS subtasks. GitHub skill release only.
