---
id: BUG-SUB-088
type: bug_subtask
title: REST089 heading scorer skips comma-separated page citations
status: Closed
created: 2026-12-04
updated: 2026-12-04
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.1
---

# BUG-SUB-088: REST089 heading scorer skips comma-separated page citations

## Description

# REST089 page citation parser bypass

## Defect
BUG-SUB-083 heading_scorer_v1.py recognizes a cited Markdown page only when the evidence token uses .md:. The same blind reader v7 OP23 answer uses .md, Heading: ... as free-text evidence, which the public answer schema permits. The parser silently returns an empty page list, so an unrelated or fabricated page in that form is not checked.

## Severity and affected version
High semantic acceptance guard defect. Windows PowerShell, Python 3.11.9, SDK 1.101.0; reviewed heading_scorer_v1.py SHA-256 f0dbeca3b69612be349400185324cda4cb9b4a9b78009ca468fee92c214e6d36; frozen v7 metadata SHA-256 89b5d35dd03fae689cea408b5744e8f8d75c7ea33a167ec4a37df7018484aa1e; OP23 answer SHA-256 0d250a844c8e8d669f8b5e01f6de8293e1ad3536a0fe0169626ea5c1cc4fc330. No tenant effect.

## Reproduction
Load the exact OP23 prerequisite dimension from v7 REST089-OP23.answer.json. source_evidence_paths returns [] for its reader/references/rest/contracts/v2/sql_queries/SqlQuery/execute_ontology.md, Public Python client route:... citation. Change only evidence to reader/references/rest/contracts/v2/connectivity/Connection/get.md, Public Python client route: wrong page; source_evidence_paths still returns [] and validate_dimension returns PENDING_REVIEW. The unchanged page heading itself exists, but the wrong evidence page bypasses validation. See TESTEXEC-083 QA comment to follow.

## Expected
Scorer recognizes and hash-binds public free-text Markdown page citations, or fails closed on unrecognized .md punctuation. Wrong-page, fabricated and missing page citations must fail before semantic PASS. Keep independent reviewer source quote and semantic basis requirements.

## Actual
Comma-separated page citation is ignored and a wrong-page mutation remains structurally PENDING_REVIEW.

## Acceptance criteria
- Developer versions the parser without changing frozen reader, v6/v7 submissions or historical reports.
- Tests cover colon and comma syntax, wrong page, fabricated page and evidence with no page citation under the public schema; exact policy reviewed by Tech Lead.
- Independent Tech Lead reviews exact scorer and aggregate hashes, positive and adverse controls.
- QA retests OP23 and all 240 native evidence citations; no semantic PASS until independent review.

## Reference
TESTEXEC-083 OP23 v7 targeted rebind; BUG-SUB-083 is the earlier heading-format correction.

## Acceptance Criteria

- [ ] TODO: Define acceptance criteria

## Related Documentation

TODO: Add links to related documentation

## Notes

TODO: Add any additional notes
