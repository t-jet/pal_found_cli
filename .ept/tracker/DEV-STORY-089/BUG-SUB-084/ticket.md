---
id: BUG-SUB-084
type: bug_subtask
title: REST089 native heading scorer rejects public prompt format
status: Duplicated
created: 2026-12-04
updated: 2026-12-04
priority: High
assignee: python-developer
reporter: qa-engineer
---

# BUG-SUB-084: REST089 native heading scorer rejects public prompt format

## Description

# REST089 heading contract mismatch

## Defect
The public reader prompt asks for an exact local heading. The private scorer permits only path-qualified rubric candidates. Frozen v6 native answers therefore cannot receive a PASS heading check even when they cite an exact heading on the bound contract page.

## Severity and affected version
High formal acceptance blocker. Windows PowerShell, Python 3.11.9, SDK 1.101.0; reviewed flow SHA-256 07df011a7db04c53ff7286cc390b1ac7402b25462f2d2289d118a0be8fb10570; frozen reader metadata SHA-256 b6296c8888ac2365e886c1a79a8e151900991b8ac4dde3d7e4b727ba65a4a9ef. No tenant effect.

## Reproduction
Compare all 40 native answer JSON dimension local_heading values with required rubric local_heading_candidates in .ept/tmp/rest089_formal_cases_20261118/rest089_formal_cases_v3.json. Tech Lead TESTEXEC-083 comment 20261204-155551-@tech-lead records 0/240 exact matches, 239/240 exact H2 titles on each case-specific contract page, 120/240 candidate suffix matches, and one absent OP23 prerequisite heading.

## Expected
Reviewed scorer accepts a verified exact heading on the case-specific hash-bound page when semantic decision and evidence support that dimension. Wrong or missing headings fail. Public-only feedback permits fresh reader correction of OP23.

## Actual
Current private candidates require path-qualified strings despite the public prompt requesting heading text. Mechanical scoring rejects valid public-format citations. OP23 prerequisite heading is absent from the cited page and cannot pass.

## Acceptance criteria
- Preserve v6 submissions and Dec 4 technical collect. Version scorer and rubric with independent Tech Lead review and positive/negative controls.
- Distinguish exact case-page heading and semantic decision checks; never normalize unrelated headings to PASS.
- Send only public feedback for OP23 to a fresh reader, freeze corrected submission with a new metadata identity, and review exact hashes.
- QA retests affected scoring under the reviewed boundary; do not claim formal 40-operation acceptance before all dimensions pass.

## Reference
TESTEXEC-083; Tech Lead review 20261204-155551-@tech-lead.

## Acceptance Criteria

- [ ] TODO: Define acceptance criteria

## Related Documentation

TODO: Add links to related documentation

## Notes

TODO: Add any additional notes
