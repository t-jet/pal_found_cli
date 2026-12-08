---
id: QUESTION-235
type: question
title: Choose paired implementation route for REST073 formal archive and register
status: Closed
addressed_to: architect
created: 2026-12-04
updated: 2026-12-05
priority: High
assignee: architect
reporter: tech-lead
time_spent_hours: 0.05
---

# QUESTION-235: Choose paired implementation route for REST073 formal archive and register

## Question

DEV-STORY-093 owns integrated 425 REST acceptance; DEV-065 owns harness files, and DEV-066 owns nonREST topic checks under DEV-STORY-070. Which route owns `maintainer/evidence/rest073/`, `maintainer/rest-domain-formal-qa-073-acceptance.json`, and the 48 REST073 register rows after final candidate QA? Name writer, independent reviewer, required scope and ticket sequence.

## Research done

Reviewed indexed BA-DES-015 and SA-DES-014, DEV-STORY-073/093/070, DEV-065/066/068, TESTEXEC-064/067, and DEV-STORY-073 QA handoff 20261204-182242. QUESTION-232 retains Resource.restore uncertainty; QUESTION-233 defines final-candidate retest. QUESTION-236 closed with Project Manager route decision 20261205-151755.

## Answer

Architect answer is comment 20261205-152017-@architect: QA files a scoped BUG-SUB under existing DEV-STORY-073; Developer writes archive and register correction after source and candidate review; independent Tech Lead and Architect review exact bytes and regression evidence; QA verifies closure; DEV-STORY-093 consumes accepted evidence. Preserve DEV-065 harness scope and DEV-066 nonREST scope. No archive or register promotion yet.

## Acceptance criteria

- [x] Route, writer, reviewer, paired regression checks and QA sequence named.
- [x] Independent QA history and DEV-065/066 scope preserved.
- [x] Final candidate source, asset, reader and review evidence required before register promotion.

## Related documentation

- `.ept/docs/document_index.md`: BA-DES-015 and SA-DES-014.
- DEV-STORY-073 Planning and delivery; DEV-STORY-093 Owned scope.
