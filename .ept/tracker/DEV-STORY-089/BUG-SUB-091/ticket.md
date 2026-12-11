---
id: BUG-SUB-091
type: bug_subtask
title: REST089 annex reader outputs omit synthetic lifecycle evidence
status: In Progress
created: 2026-12-04
updated: 2026-12-11
priority: High
assignee: python-developer
reporter: tech-lead
time_spent_hours: 0.1
---

# BUG-SUB-091: REST089 annex reader lifecycle evidence

## Defect and evidence

The frozen v13 independent score `.ept/tmp/rest089_exec083_v13_semantic_review/independent_semantic_score_v13.json` (SHA-256 `f084bab7b3670727deece0844130f1b80b3c57c1c5adbed55859cbcf7be79bb8`) records annex case, source and trace. In v13, A01-A03 and A05-A06 returned local effects without SDK requests; A04 parsed generated Arrow without binding it to SDK response closure; A08 listed definitions without applying field variants and error parameters to operation decisions. A07 had nine guarded denials. V14 changed A01-A06, A08 and A09 code; only A07 code stayed byte-identical. V14 QA technical report `.ept/tmp/rest089_exec083_v14_qa_audit/qa_technical_audit_v14.json` (SHA-256 `e838485b329e009a8e6517cb32f90465bfa875a9b6dbeade7de4c78fb7db97d0`) records 550/557 technical passes and seven interface failures, not an independent v14 semantic score. BUG-SUB-101/102/103 track the separate A09 leaf and comparator defects.

## Reproduce and boundary

Compare v13 semantic rows `REST089-A01` through `REST089-A09` with their bound public prompt, reader code and observation hashes. Compare v13/v14 annex submission hashes; eight code files changed and A07 did not. Read the v14 guarded observation and QA audit without replacing the historical result. Current v15 guarded collect and semantic review are separate pending checks. The environment is the old 4,371-file public reader stage, SDK-backed fake transport, public access denied and no live tenant.

## Expected versus actual

The annex reader should demonstrate the synthetic lifecycle named in each public task through captured SDK calls, results, errors and finite closure where specified. V13 gaps above remain historical; v14 changes require independent source-grounded review before classification. Q238 removes undisclosed eight-guide and page-limit predicates from the frozen A09 reader verdict; G1 checks required guides and page limits separately. Q240 confines A02-A06 scoring to published tasks and supplied values.

## Acceptance criteria

- [ ] Preserve v13/v14 submissions, reports, prompt and observations. Bind any subsequent reader correction to a new version, public-safe feedback, reader identity, code hashes and guarded output hashes.
- [ ] Review A01 import and pagination, A02 subscriber commit/readback, A03 SQL submit/status/result identity, A04 chosen SQL route and Arrow limits, A05 selective secret and uncertain-write reconciliation, and A06 supported modes plus first-chunk stream closure against the published prompts and actual SDK traces. Do not demand undisclosed nested field names or unprompted branches.
- [ ] Review A08 model/error meanings as applied to operation decisions. Review A09 public navigation, source attribution and contract/model definition leaves; keep guide/page-limit G1 and full source fidelity G3/G7 separate. Preserve A07 denial checks.
- [ ] Score each of nine annexes on its six published semantic dimensions after a guarded technical result, with explicit pass/fail evidence per dimension and adverse lifecycle controls. Keep unresolved dimensions PENDING. No live tenant claim or formal 40-operation acceptance.

## Related documentation

- `.ept/docs/deliverables/development/FEATURE-015-rest-authoring-contract.md`
- `.ept/docs/deliverables/architecture/SA-DES-014-offline-development-knowledge/verification-and-delivery.md`
- QUESTION-238 and QUESTION-240 Architect decisions in tracker comments
