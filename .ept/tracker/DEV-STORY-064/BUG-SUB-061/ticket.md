---
id: BUG-SUB-061
type: bug_subtask
title: Ontology guide rejects approved selectV2-only object-set loads
status: Closed
created: 2026-11-30
updated: 2026-11-30
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.1
---

# BUG-SUB-061: Ontology guide rejects approved selectV2-only object-set loads

## Description

## Defect
The local Ontology input and object-set guides describe selectV2 as incompatible with the three object-set load methods, although the approved v2 API accepts selectV2 without select. Architect QUESTION-221 resolved the CLI route for SDK 1.101.0. The guides must follow that approved route after CLI compatibility work.

## Reproduction
Read pal-found-ontologies/references/inputs.md and pal-found-ontologies/references/ontology-object-set.md at FEATURE-015 candidate a21a3be. Compare their selectV2/load guidance with TESTCASE-065 offline reproduction comment 20261130-194249, Tech Lead ruling 20261130-195415, and QUESTION-221 Architect decision 20261130-201715. No tenant execution was performed.

## Expected
For load, load_multiple_object_types, and load_objects_or_interfaces, show one nonempty select family. selectV2-only uses typed objectSet and selectV2, omits select, and names explicit preview=true for the two preview routes. Explain pinned SDK 1.101.0 compatibility adapter boundary. Reject both/neither families and empty select=[] as workaround. Keep source, authentication, timeout, error, and offline evidence limits clear.

## Actual
Current guide wording treats selectV2-only as unsupported for these loads and leaves the approved v2 path inaccessible to a reader.

## Verification
Developer updates only owned guide pages after BUG-053 adapter; independent source and semantic review, then TESTEXEC-066 retest. This ticket does not approve live tenant behavior.

## Acceptance Criteria

- [ ] TODO: Define acceptance criteria

## Related Documentation

TODO: Add links to related documentation

## Notes

TODO: Add any additional notes
