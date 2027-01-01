---
id: DEV-STORY-097
type: dev_story
title: Offline Code Repository custom CI and FAQ recovery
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
release_notes: Custom CI and FAQ offline guide recovery
---

# Offline Code Repository custom CI and FAQ recovery

## Scope

T03/T05, owner FEATURE-015 comment `20261218-122319-@project-manager`; WORK-045 Architect `20261220-133327` and QA `20261220-133240`. Remediate only Custom CI and repository FAQ gaps in guides historically owned by closed DEV-STORY-062. Preserve its accepted pilot.

Official sources: `https://www.palantir.com/docs/foundry/code-repositories/custom-ci` (response SHA-256 `ac7a8ba91db167458898e4f84ac85add88330308f81298d50a5bd915c03e96e5`) and `https://www.palantir.com/docs/foundry/code-repositories/faq` (`29e1b94d315bdb6d186078ecbc333b33d2058841f7661840903710ec5bb83e2d`). Current published `references/pipelines/repositories.md` SHA-256 `6d9b389a7d9ea72d59fad21701cde88f604ca837c69dfe56f55d7daede0be64b` and `references/pipelines/testing.md` `5c6b7296ddc53674229eb68065ff204a3b38166624433a0130710629b1b942b3`. WORK-045 comments `20261220-133130-@ba` and `20261220-133148-@ba` hold retrieval and anchor metadata.

## Acceptance criteria

- Given prepared `ci.yml`, custom job request and allowed or denied Source/secret access, when reader plans `ci.additions.yml`, then reader identifies beta prerequisites, job/check outcome and denied-access stop without exposing a secret.
- Given a selected FAQ repository lifecycle or dependency/preview/build failure, when reader diagnoses it, then reader identifies evidence, check/build distinction and bounded recovery.
- Independent same-body source review and role-neutral QA bind exact candidate guide bytes. No live tenant CI credit.

## Planning

Candidate 3 points; groom for one sprint with required DESIGN, DEV, UNITTEST, CODEREVIEW, TESTCASE, TESTEXEC and DEVOPS subtasks. GitHub skill release only.
