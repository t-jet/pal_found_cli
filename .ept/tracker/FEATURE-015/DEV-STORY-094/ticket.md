---
id: DEV-STORY-094
type: dev_story
title: Document offline Python library discovery and sharing
status: Closed
feature_request: FEATURE-015
epic: EPIC-015
created: 2026-12-16
updated: 2026-12-20
priority: High
resolution: Done
assignee: python-developer
reporter: ba
component: skills
story_points: 5
release_notes: Local Python library discovery, version and backing-repository guidance plus tagged Foundry Conda library sharing and consumer checks.
---

# Python library discovery and sharing

## Business outcome
Reader selects, adds and shares a Foundry Python library from local guidance and declared repository access.

## Scope and trace
T38; owner FEATURE-015 comments 20261216-164415/164719/164745; BA-ANA-016 BR-015-13/AC-015-13; BA-DES-015 BD-015-63/64; QA N01/N02. Sources: official transforms-python/use-python-libraries and share-python-libraries. Foundry Conda library publication is distinct from this project's GitHub skill release. Deprecated shared channel is not the default.

## Acceptance criteria
- Local guide covers search/add/version pin, meta.yaml review/checks and backing-repository denied access.
- Sharing covers package identity, tag/check outcome, consumer permissions/reference/version and failure recovery.
- Independent source and role-neutral QA scores N01 and N02 separately on an exact candidate. A synthetic plan cannot claim a live Foundry package was published.

## Planning
Candidate 5 points. Grooming confirms one-sprint scope and creates required DESIGN, DEV, UNITTEST, CODEREVIEW, TESTCASE, TESTEXEC and DEVOPS subtasks. DEV-STORY-062 pilot acceptance and T37 REST contracts remain separate.
