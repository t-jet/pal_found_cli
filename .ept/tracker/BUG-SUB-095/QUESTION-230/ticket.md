---
id: QUESTION-230
type: question
title: 'REST089 public citation: is page em dash heading valid?'
status: Closed
addressed_to: tech-lead
created: 2026-12-04
updated: 2026-12-04
priority: High
assignee: tech-lead
reporter: qa-engineer
time_spent_hours: 0.25
---

# QUESTION-230: REST089 public citation: is page em dash heading valid?

## Description

## Question
Does frozen public `reader_prompts_v3.json` permit `reader/references/rest/contracts/...md — Exact H2: quote` as a page-qualified evidence citation? The schema requests exact local headings and free-text evidence but gives no colon/comma-only syntax. Should the versioned scorer accept this form after exact path/H2 binding, or should reader receive a reviewed public syntax correction?

## Evidence
V8 metadata SHA-256 `aed3165cfaa3543258968670aad7879c5325597ab273c033ed0e6e34740feca5`; all 240 native evidence rows use em-dash syntax. Reviewed BUG088 scorer SHA-256 `c35f0efe1fe898125b8c18cddf3d78b8fcb0a676db25afaf2a3d8c89d165f5cd` rejects all with `ValueError: unrecognized page citation`. QA static report SHA-256 `74d4e6f7657e50b3541c492ea3c68d3a649085d16a495619c0825ea1d2406f88`. Example OP01 page and H2 exactly match staged contract; no semantic score yet.

## Decision requested
Rule on public contract and cite exact source. If accepted, require parser positive control and wrong-page, wrong-heading, malformed, escaping and unbound negatives. If not, specify public-safe corrective feedback and preserve v8. No silent normalization or formal PASS.

## Acceptance Criteria

- [ ] TODO: Define acceptance criteria

## Related Documentation

TODO: Add links to related documentation

## Notes

TODO: Add any additional notes
