---
id: DEV-STORY-098
type: dev_story
title: Offline repository and Java transform test routing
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
story_points: 3
release_notes: Repository and Java unit-test offline guide recovery
---

# Offline repository and Java transform test routing

## Scope

T05, owner FEATURE-015 comment `20261218-122319-@project-manager`; WORK-045 Architect `20261220-133327` and QA `20261220-133240`. Remediate integrated repository unit-test routing and Java batch setup in guides historically owned by closed DEV-STORY-062. Preserve accepted Python batch pytest/plugin/.maestro and streaming exclusion; add Python source-specific fixtures/output only when an independently reviewed task requires them.

Official sources: `https://www.palantir.com/docs/foundry/code-repositories/unit-tests` (SHA-256 `40e92f319b8f738fef864e4fb49aa1a080a65aa2da8bb806d32330f4cc073b16`), `https://www.palantir.com/docs/foundry/transforms-java/unit-tests` (`f1cde4d265c520a8402e713de3ffe8fc2d1833fb4e7c0cbd6baba4d678adfd1a`) and `https://www.palantir.com/docs/foundry/transforms-python/unit-tests` (`c5bd3c8b72ff1775933e487fcbf182a8e240ff6411c154b03ecb0d107f1a0ff5`). Published `references/pipelines/testing.md` SHA-256 `5c6b7296ddc53674229eb68065ff204a3b38166624433a0130710629b1b942b3`; `references/pipelines/python-transforms.md` `b7a7209b11a18025261caac709e5d932febf4fe53ec1da039dc0d4619179aeff`. WORK-045 comments `20261220-133130-@ba` and `20261220-133148-@ba` hold retrieval and anchor metadata.

## Acceptance criteria

- Given repository type and language, when reader chooses a test route, then reader uses integrated discovery/check behavior and applicable language procedure.
- Given Java batch and streaming fixtures, when reader plans tests, then reader uses supported Java setup/result checks and rejects unsupported streaming tests.
- Given Python batch fixture, when reader compares current local guidance with source, then reader preserves existing supported steps and adds only confirmed missing fixture/result interpretation.
- Independent same-body source review and role-neutral QA score each runtime separately; no tenant execution credit.

## Planning

Candidate 3 points; groom for one sprint with required DESIGN, DEV, UNITTEST, CODEREVIEW, TESTCASE, TESTEXEC and DEVOPS subtasks. GitHub skill release only.
