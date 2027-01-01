---
id: DEV-STORY-099
type: dev_story
title: Offline Python transform debugging
status: Blocked
feature_request: FEATURE-015
epic: EPIC-015
created: 2026-12-20
updated: 2027-01-01
priority: High
assignee: python-developer
reporter: ba
component: skills
story_points: 2
release_notes: Python preview/build diagnostics offline guide recovery
---

# Offline Python transform debugging

## Scope

T04/T05, owner FEATURE-015 comment `20261218-122319-@project-manager`; WORK-045 Architect `20261220-133327` and QA `20261220-133240`. Remediate Python debugging guide gap historically owned by closed DEV-STORY-062; preserve its accepted pilot.

Official source requested URL `https://www.palantir.com/docs/foundry/transforms-python/debugging/`, effective URL `https://www.palantir.com/docs/foundry/transforms-python/debugging` (response SHA-256 `41630d76c82d42a9214623547a6f0007c69f1f20b9b3080a8ef1fa09ab3cdcfe`). Published `references/pipelines/local-development.md` SHA-256 `d21538f18ef0bc339d25aaf1ce74771545e92af05c52873fc411091fa6ee34c6` and `references/pipelines/python-transforms.md` `b7a7209b11a18025261caac709e5d932febf4fe53ec1da039dc0d4619179aeff`. WORK-045 comments `20261220-133130-@ba` and `20261220-133148-@ba` hold retrieval and anchor metadata.

## Acceptance criteria

- Given separate preview and build failure fixtures, when reader diagnoses each, then reader chooses debugger, traceback, logging or build metrics appropriate to the failure and records observable evidence.
- Given incomplete evidence, when reader selects recovery, then reader stops or requests the missing diagnostic and does not infer a successful build from preview.
- Independent same-body source review and role-neutral QA bind exact guide bytes; no live tenant build credit.

## Planning

Candidate 2 points; groom for one sprint with required DESIGN, DEV, UNITTEST, CODEREVIEW, TESTCASE, TESTEXEC and DEVOPS subtasks. GitHub skill release only.
