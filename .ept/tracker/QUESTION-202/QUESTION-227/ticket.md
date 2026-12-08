---
id: QUESTION-227
type: question
title: Where may QA retain official source HTML for TESTCASE-065?
status: Closed
addressed_to: architect
created: 2026-12-04
updated: 2026-12-05
priority: High
assignee: architect
reporter: qa-engineer
time_spent_hours: 0.75
---

# QUESTION-227: Where may QA retain official source HTML for TESTCASE-065?

## Description

## Question
Tech Lead ruling QUESTION-202/20261204-171351 requires retained official HTML bytes and SHA-256 for each material assertion in eight T topics before per-dimension source evidence can be promoted. Work-instructions c2 permits new files only for stakeholder deliverables explicitly listed in Acceptance Criteria under .ept/docs/deliverables; raw HTML snapshots are source evidence, not a listed deliverable. Which compliant durable location or tracker mechanism should QA use for exact official HTML bytes, source identity/version, excerpt and review provenance? May the existing .ept/tmp extracted-text source inventory be used only as discovery?

## Research done
Local map SHA 873219ad supplies 48 exact local sections but no official snapshots. .ept/tmp/feature015_topic_sources.json has extracted text for 27 of 32 unique eight-topic source URLs and no raw HTML or hashes; five URLs are absent. Six URL hashes appear elsewhere in expected.json, but raw bytes were not found in reviewed candidate evidence. Temporary .ept/tmp files are cleaned and cannot support durable independent review.

## Requested answer
Name a workflow-compliant durable source-byte artifact or authorized ticket-comment evidence mechanism and ownership/review rule. Clarify handling for fresh fetches versus independently reviewed historical snapshots. Until resolved, QA will not write per-dimension official PASS or promote the A01-A20 audit ledger.

## Acceptance Criteria

- [ ] TODO: Define acceptance criteria

## Related Documentation

TODO: Add links to related documentation

## Notes

TODO: Add any additional notes
