---
id: QUESTION-231
type: question
title: REST089 em dash prose and cross-heading citation binding
status: Closed
addressed_to: tech-lead
created: 2026-12-04
updated: 2026-12-04
priority: High
assignee: tech-lead
reporter: python-developer
time_spent_hours: 0.5
---

# QUESTION-231: REST089 em dash prose and cross-heading citation binding

## Description

## Question
QUESTION-230 accepts page — Exact H2: quote and says explicit H2 must equal dimension local_heading. Frozen v8 contains two additional forms. Is page — prose with no explicit H2 a valid page citation when local_heading is independently verified? May evidence cite a different exact H2 on the same case page, or must every explicit H2 equal the dimension local_heading? State the fail-closed parser rule for colon-bearing prose such as Wire request: POST.

## Research Done
Reviewed QUESTION-230 answer 20261204-174607, BUG-SUB-095 and approved SA-DES-014 sections 2.1/2.3 and verification gates. Strict versioned scorer hash 8bccc770094b7f5c4778740d9adc091295efe87dbd1cd4d4ac42819fa10c5978; v8 static replay hash 8421f637dc37ece2426543044238d08f4fdead6e549d9d71b59ba0ac3ca7e6c1 yields 41/240 native pending and 199 structural fail: 159 unrecognized `.md — prose`; 40 explicit H2 differs from local_heading. OP01 prerequisites includes page — Public Python client route names... and page — Documented operation errors: ...; OP01 exact_steps includes page — SDK invocation contract: ... and page — Wire request: POST.... These are on the bound case page, but current strict rule cannot accept them all. Public v3 asks exact local heading and free-text evidence, and does not specify evidence punctuation.

## Decision needed
Give exact accepted grammar and binding rule for unlabeled prose and other on-page H2 citations. Clarify whether source-evidence H2 equality to local_heading applies to every citation or only the primary one. No reader, QA, host, or frozen metadata edit and no formal PASS pending answer.

## Acceptance Criteria

- [ ] TODO: Define acceptance criteria

## Related Documentation

TODO: Add links to related documentation

## Notes

TODO: Add any additional notes
