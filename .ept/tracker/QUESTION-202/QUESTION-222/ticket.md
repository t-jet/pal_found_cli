---
id: QUESTION-222
type: question
title: Resolve Functions Query version and preview source drift for A11
status: Closed
addressed_to: architect
created: 2026-11-30
updated: 2026-12-01
priority: High
assignee: architect
reporter: qa-engineer
time_spent_hours: 0.25
---

## Question
For A11 standalone `pal-found-functions`, which version-selection contract governs current guidance when frozen SDK 1.101.0 says omitted `version` executes the most recently published Query, possibly prerelease, while current official Functions Query API says default `SEMANTIC_VERSION` selects highest stable and `PUBLISH_TIME` selects publication order? SDK 1.101.0 lacks `latestVersionResolution`. What preview and OAuth scope wording is required for execute, get and streaming execute?

## Research done
QUESTION-202 comment 20261130-223807-@qa-engineer binds clean si10 page SHA-256 `5efbd2d76c17620f5ec5dc0bf70de0dec5a48a0084b4c146f90ce050750bbaef`, frozen SDK query.py SHA-256 `5242d695ca2cc7ae2ea0afccc814bece3f3d77bea98a5c11beb53ec2e4dedcde`, and three current official API response hashes and URLs. Historical whole-page PASS matches frozen SDK and remains intact. Current official API documents preview and `api:functions-execute` for execution, `api:functions-read` for get. Indexed SA-DES-014 requires frozen SDK fidelity and official source review but does not choose how later API behavior affects this standalone CLI. Search found no duplicate ticket. No tenant or reader run.

## Requested answer
Specify approved source precedence and exact version/access guidance or compatibility boundary. Identify correction owner if needed. Keep current source and tenant outcome pending until reconciled.

## Acceptance criteria
- Answer gives version-selection and preview/access wording without an invented runtime guarantee.
- Answer identifies owning ticket for any needed correction and QA current-page review boundary.
