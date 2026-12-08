---
id: BUG-SUB-049
type: bug_subtask
title: Integrated Ontology candidate omits reviewed decision test
status: Closed
created: 2026-11-30
updated: 2026-11-30
priority: High
assignee: python-developer
reporter: qa-engineer
component: skills
time_spent_hours: 0.05
---

# BUG-SUB-049: Integrated Ontology candidate omits reviewed decision test

## Description

# Ontology decision test missing from integrated candidate

## Severity and affected version
High release-verification gap at skills candidate a5a5d4bd0f990095e5b8aad639cd9590e1d13e26. Reviewed DEV-067 candidate a5fa6f58efc7bf9d69f08ca70c8f185432331e2e contains the test.

## Reproduction
Run `git -C .ept/tmp/ontology_dev064 ls-tree HEAD tests/test_ontology_decision_examples.py`: tracked blob cf2d096b144af26be3b230368f9f9d8957cb444e. File SHA-256 D3DF691B51ED93757E5014A4A768CC2BD685E30C91402B14CE5D46605F1403F5. Run `git -C pal_found_cli_skills/.ept/tmp/si ls-tree HEAD tests/test_ontology_decision_examples.py`: no entry. `git diff --name-status a5fa6f5 a5a5d4b --` across Ontology leaves, fixtures, overview and test shows only deletion of this test. `rg` over integrated tests finds no index_objects, interface_view, highValueSummary, validate_priority or recover_submission assertions. No formal reader was run.

## Expected and actual
Expected integrated skills candidate retains reviewed decision regression for T11-T16/J4/J5 and preserves 13 passing Ontology tests reported by CODEREVIEW-067 comment 20261129-214247-@architect. Actual six leaves, overview and three fixture blobs are unchanged, but their reviewed test is absent from integrated candidate.

## Acceptance criteria
- Restore the exact reviewed test or source-equivalent test on the integrated candidate, with provenance.
- Run focused Ontology suite in a reviewed offline fixture environment and document exit/output.
- Independently review the adopted test and verify no cross-topic drift.

## References
TESTEXEC-066 readiness; DEV-STORY-064 and DEV-067/UNITTEST-066/CODEREVIEW-067. This is an integrated test-evidence defect, not a tenant or isolated-reader result.

## Acceptance Criteria

- [ ] TODO: Define acceptance criteria

## Related Documentation

TODO: Add links to related documentation

## Notes

TODO: Add any additional notes
