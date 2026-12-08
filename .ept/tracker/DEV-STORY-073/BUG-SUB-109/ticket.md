---
id: BUG-SUB-109
type: bug_subtask
title: REST073 formal QA archive and 48-row register handoff absent
status: In Progress
created: 2026-12-05
updated: 2026-12-05
priority: High
assignee: python-developer
reporter: qa-engineer
component: skills
---

## Defect
Severity: High. Affected version: skills Git commit 964463908f4cd1d9e6b43c270c149c4c6cfff7ce; frozen TESTEXEC-067 candidate 55926d6c752c3b69b7481946ca518991347f6028; SDK 1.101.0 commit 168d51910570b6966afa2320333ab36f6a3f7ccf.

## Reproduction
From parent repository run git -C pal_found_cli_skills ls-tree -r --name-only 964463908f4cd1d9e6b43c270c149c4c6cfff7ce maintainer/evidence/rest073 maintainer/rest-domain-formal-qa-073-acceptance.json. Result: zero paths. Inspect maintainer/rest-domain-authoring-register.json at that commit: 48 DEV-STORY-073 operation rows have independent_qa_status pending and independent_qa_agent unset. No credential needed. TESTEXEC-067 QA result comment 20261204-173539-@qa-engineer identifies 868 guarded traces and 48/48 synthetic operation PASS on frozen stage.

## Expected
DEV-STORY-073 delivers immutable hash-bound Governance evidence to DEV-STORY-093: 868 original reader-v6 traces, aggregate and public/private reviewed reports, per-ID source/assets/citations, exact 48-ID formal QA manifest, reviewer identities and synthetic scope. Register status changes only after final candidate/source review and QA verification. Tech Lead and Architect independently review exact bytes; DEV-065 verifier consumes bound results.

## Actual
Archive and formal manifest absent at checked commit; 48 QA register rows pending. Frozen synthetic QA success is not preserved as candidate-bound formal evidence. Ten source/asset paths differ between 55926d6 and checked 9644639, affecting 32 distinct IDs per QUESTION-233; Resource.restore remains source-UNCERTAIN per QUESTION-232 and Q234 limited variance design is pending. No 425-operation acceptance or live tenant claim.

## Acceptance criteria
- [ ] Developer archives exact original and final byte hashes, 868 traces, 48 IDs and distinct author, QA, reader and independent reviewer bindings outside distributed skill; preserves historical failures.
- [ ] Developer produces reviewed 48-row formal manifest and register update only after Q234 design approval, ten-path correction, independent delta review and final candidate-bound TESTEXEC-064 retest.
- [ ] Tech Lead and Architect review exact bytes and regression evidence; QA verifies manifest, paths, hashes, 48-ID equality and zero premature PASS.

References: DEV-STORY-073 comment 20261204-182242-@qa-engineer; TESTEXEC-067; QUESTION-232/233/234; TESTEXEC-064 and DEV-STORY-093. No implementation or QA closure asserted.
