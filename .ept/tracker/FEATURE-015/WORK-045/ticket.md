---
id: WORK-045
type: workitem
title: Design later-phase December source remediation
status: Closed
created: 2026-12-20
updated: 2026-12-20
priority: High
assignee: ba
reporter: ba
estimated_hours: 3
time_spent_hours: 3.0
---

# WORK-045: Design later-phase December source remediation

## Scope

After DEV-STORY-094–096 integrate, review eight distinct official references from FEATURE-015 comment `20261218-122319-@project-manager` against the exact released local guides. Custom CI, Code Repositories FAQ, repository/Java/Python unit tests and Python debugging concern T03–T05 and closed DEV-STORY-062. Functions TSv1 unit tests concern T15 and closed DEV-STORY-064. Plugin/JDBC permissions concern T31/T33 and DEV-STORY-067 in QA. Advanced compute repeats T39/DEV-STORY-095 and remains outside this work.

## Acceptance criteria

- Given each requested reference and a fixed retrieval method, when BA records the source evidence, then the record contains requested and effective URL, retrieval parameters, response SHA-256, exact heading/anchor and review time, with no retained raw HTML.
- Given source-supported claims and exact current guide bytes, when Architect and QA independently review them, then each claim has separate source-support and local-coverage verdicts, a named owner and an offline synthetic acceptance check.
- Given a confirmed guide gap in closed DEV-STORY-062 or DEV-STORY-064, when implementation is planned, then a linked remediation ticket owns the bounded correction while historical pilot verdicts remain unchanged.
- Given a confirmed T31/T33 permission gap, when DEV-STORY-067 scope is amended, then its owner and QA approve the specific requirement and case before implementation or promotion.

## Deliverables

- BA-DES-015 source/claim trace amendment under `.ept/docs/deliverables/business_design/` and matching document-index entry.
- Tracker comments with reviewed source metadata, current-guide hash, gap decisions, owner routing and deferred versus ready status.

## Related documentation

BA-DES-015 section 8.6; SA-DES-014 additional Python transform workflows; FEATURE-015 topic acceptance cases, December 18 design trace; `.ept/docs/document_index.md`.

## Dependency

First-phase DEV-STORY-094–096 integration is complete. This work has no remaining scheduling hold from that phase. No implementation ticket advances before independent source and local-gap verdicts.
