---
id: BUG-SUB-083
type: bug_subtask
title: REST089 native heading scorer rejects public valid citations
status: Closed
created: 2026-12-04
updated: 2026-12-05
priority: High
assignee: python-developer
reporter: tech-lead
time_spent_hours: 0.1
---

# BUG-SUB-083: REST089 native heading scorer rejects public valid citations

## Description

## Defect
TESTEXEC-083 frozen v6 native answers use short exact local headings as requested by public prompt, while private semantic rubric requires path-qualified candidate strings. Across 40 answers and 240 dimensions, 0 exact candidates match; 239 headings exist on their case-specific staged contract pages. One OP23 citation names a heading absent from its cited page and must remain a reader failure.

## Reproduction and evidence
TESTEXEC-083 Tech Lead comment 20261204-155551-@tech-lead gives counts, SHA-256 bindings, examples and scoped HOLD. Compare reader_prompts_v3.json schema with rest089_formal_cases_v3.json semantic_rubric and observe_results.py aggregate assertion.

## Expected
Versioned scorer accepts exact hash-bound local page headings when semantic evidence supports them, without substituting a different hidden oracle heading. Invalid OP23 citation remains FAIL or receives public-only correction. Preserve frozen reader and observation evidence. Independent Tech Lead review and QA retest required.

## Acceptance Criteria

- [ ] TODO: Define acceptance criteria

## Related Documentation

TODO: Add links to related documentation

## Notes

TODO: Add any additional notes
