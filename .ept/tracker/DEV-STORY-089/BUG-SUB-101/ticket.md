---
id: BUG-SUB-101
type: bug_subtask
title: REST089 A09 resource leaves include Python examples
status: Closed
created: 2026-12-04
updated: 2026-12-05
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.0158
---

# REST089 A09 resource leaf classification defect

## Severity and affected version
- High. Frozen v13 reader under immutable skills candidate 51f594c; SDK 1.101.0. A09 submission SHA-256 2be1ed4cdd4099c7172c98857a5d10d924ae6b1fab008171242ea8504de4bd00.

## Reproduce
1. Read .ept/tmp/rest089_host_v13_collect/reader_assessor_runtime/REST089-A09.observed.json (SHA-256 954c7507c9d49fab1f7225febdb1b2e35bdbfae9235b2cb3864671c30ba9be59).
2. Inspect outcome.value.observations.resource_leaves. Filter entries outside references/rest/contracts/ and references/rest/models/.
3. Observe 43 non-definition paths: 31 Python examples under examples/rest/087/v2/models and 12 resource guides under references/rest/v2/models. Examples: examples/rest/087/v2/models/Experiment/get.py and references/rest/v2/models/Experiment.md.

## Expected versus actual
- Expected: sorted local contract/model definition leaf paths only for the public A09 field, per Q238 scope.
- Actual: 3,732 returned leaves include 31 Python examples and 12 resource guides. The frozen A09 predicate matches any /models/ segment. Guarded technical probe passes; semantic complete_inputs_results fails.
- Architect TESTEXEC-083 comment 20261204-213408 rules that unlinked missing-definition detection is outside this frozen public task. In the linked-definition control, the exact reader reported three missing links. A09 failure_recovery is PASS_SCOPED for that observed scope; no general completeness claim.

## Acceptance criteria
- [ ] Corrected A09 returns only contract/model definition leaves and excludes both wrong categories.
- [ ] Adverse fixtures with a Python example under examples/rest/087/v2/models and a guide page under references/rest/v2/models stay outside resource_leaves.
- [ ] Existing forty-operation identity, local links, attribution, linked missing-page detection, guard denials and other A09 outputs retain their reviewed behavior.
- [ ] New reader submission and guarded observation are hash bound; independent Tech Lead rereviews six A09 dimensions before QA retest or defect closure.

## References
TESTEXEC-083; versioned v13 semantic score .ept/tmp/rest089_exec083_v13_semantic_review/independent_semantic_score_v13_v3.json SHA-256 085732b6e5521a72fb731ee16ea1b79d0157811e91a75ab621c99989de2b60ce. Historical v1/v2 reports remain preserved. Parent DEV-STORY-089 Contains LINK-02429; TESTEXEC RelatesTo LINK-02430 and Blocks LINK-02431. No live tenant claim.
