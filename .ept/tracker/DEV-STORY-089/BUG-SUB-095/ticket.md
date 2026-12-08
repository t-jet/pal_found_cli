---
id: BUG-SUB-095
type: bug_subtask
title: REST089 scorer rejects em-dash page and heading citations
status: Closed
created: 2026-12-04
updated: 2026-12-04
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.15
---

# BUG-SUB-095: REST089 scorer rejects em-dash page and heading citations

## Description

## Defect
V8 same-reader native answers use `reader/references/rest/contracts/...md — Heading: quote` in all 240 dimension evidence rows. Public v3 written-answer schema asks exact local headings and free-text evidence without prescribing colon/comma punctuation. Reviewed BUG-SUB-088 `heading_scorer_v2.py` SHA-256 `c35f0efe1fe898125b8c18cddf3d78b8fcb0a676db25afaf2a3d8c89d165f5cd` recognizes only `.md:` and `.md, Heading:`. Its `source_evidence_paths` raises `ValueError: unrecognized page citation` on the em-dash form.

## Affected version and reproduction
Reader v8 metadata SHA-256 `aed3165cfaa3543258968670aad7879c5325597ab273c033ed0e6e34740feca5`; frozen public prompt SHA-256 `83ebc743e79e015c61391f145922e83e7859f2a1ff95b3779e982ebe94e47ad2`. Run QA static check `.ept/tmp/rest089_exec083_semantic_review_dec4/audit_v8_static.py`; report `.ept/tmp/rest089_exec083_semantic_review_dec4/v8_static_checks.json` SHA-256 `74d4e6f7657e50b3541c492ea3c68d3a649085d16a495619c0825ea1d2406f88`. It records 240/240 native structural failures and 294 semantic dimensions pending. Example `REST089-OP01.answer.json` capability evidence begins `reader/references/rest/contracts/v2/connectivity/Connection/create.md — Purpose and parameter meaning:` and matches exact staged page/H2. No reader file changed by QA.

## Expected
After Tech Lead confirms public citation contract, scorer accepts a page-qualified em-dash heading citation only when path and H2 exactly match the bound staged case page. It rejects wrong-page, wrong-heading, malformed, escaping or unbound citations. Free-text evidence without `.md` stays pending semantic review. Preserve v6/v7 scorer reports and v8 answers.

## Actual
All 240 native dimensions are rejected before semantic review because punctuation is unrecognized. This is a structural parser hold, not a semantic FAIL. No 40-operation PASS or tenant effect claimed.

## Validation plan
Version parser and controls after independent TL contract ruling. Reproduce v8 exact bytes, test em-dash positive and wrong-page/wrong-H2 negatives, bind new scorer hash, then rerun 240 structural checks and independent semantic review. TESTEXEC-083 remains In Progress.

## Acceptance Criteria

- [ ] TODO: Define acceptance criteria

## Related Documentation

TODO: Add links to related documentation

## Notes

TODO: Add any additional notes
