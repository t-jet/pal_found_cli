---
id: BUG-SUB-090
type: bug_subtask
title: REST089 frozen native reader answers fail scoped semantic rubric
status: In Progress
created: 2026-12-04
updated: 2026-12-11
priority: High
assignee: python-developer
reporter: tech-lead
time_spent_hours: 0.4
---

# BUG-SUB-090: REST089 native reader semantic gaps

## Defect and evidence

The frozen v13 independent score `.ept/tmp/rest089_exec083_v13_semantic_review/independent_semantic_score_v13.json` (SHA-256 `f084bab7b3670727deece0844130f1b80b3c57c1c5adbed55859cbcf7be79bb8`) records source, answer and trace for each of 40 native cases and six dimensions. Many answers name a model or error without applying its field, alias, union or error parameter to the operation. Several lifecycle follow-up checks are described without an observation. OP23 says its fixture timed out although its guarded success returned Arrow IPC bytes. All 80 native code and answer files are byte-identical between v13 and frozen v14.

## Reproduce and boundary

Read native rows `REST089-OP01` through `REST089-OP40` in that score, then compare bound answer hashes, local page hashes and observation hashes in each row with the frozen v13/v14 submissions and guarded trace. The scored v13 environment used the old 4,371-file public reader stage, SDK-backed fake transport, public access denied and no live tenant. The v14 native submissions did not change. Historical results remain evidence, not a new verdict for the active v15 collect.

## Expected versus actual

Each answer should apply the operation-specific lifecycle, prerequisite and access boundary, typed inputs and results, model/error meaning, success check and bounded recovery to its observed synthetic call. The v13 score documents gaps in these six dimensions. Reader correction must use public task, local pages and public-safe feedback; the private scorer remains with QA.

## Acceptance criteria

- [ ] Preserve v13/v14 submissions, reports and answer hashes. Correct native answers only in a new versioned blind-reader packet after the frozen v15 replay.
- [ ] Bind the new prompt/feedback version, reader identity, all 40 answer and code hashes, staged page/source hashes and guarded request/result/error/closure traces.
- [ ] Independently review all six dimensions for each of 40 operations against the published task and exact local headings. A dimension passes only when the answer applies its source meaning and the claimed synthetic observation is present.
- [ ] Resolve the OP23 timeout-versus-success statement using its bound Arrow trace. Record remaining failures by case and dimension; do not infer a live tenant effect or formal acceptance.

## Related documentation

- `.ept/docs/deliverables/development/FEATURE-015-rest-authoring-contract.md`
- `.ept/docs/deliverables/architecture/SA-DES-014-offline-development-knowledge/verification-and-delivery.md`
- `.ept/docs/deliverables/development/FEATURE-015-rest-operation-partitions.json`
