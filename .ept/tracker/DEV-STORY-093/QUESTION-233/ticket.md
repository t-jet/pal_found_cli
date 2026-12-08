---
id: QUESTION-233
type: question
title: Decide REST073 candidate-delta retest boundary before 48-row promotion
status: Closed
addressed_to: architect
created: 2026-12-04
updated: 2026-12-05
priority: High
assignee: architect
reporter: qa-engineer
time_spent_hours: 0.04
---

# QUESTION-233: Decide REST073 candidate-delta retest boundary before 48-row promotion

## Description

## Question
What source/semantic and reader QA must be repeated before REST073 48-operation evidence from frozen candidate `55926d6c752c3b69b7481946ca518991347f6028` can bind checked register candidate `964463908f4cd1d9e6b43c270c149c4c6cfff7ce` or a later immutable integration SHA? Identify affected operation IDs, shared facts, approved reuse boundary and reviewer roles. Do not copy PASS statuses across changed bytes without review.

## Exact observed delta
Six 073 behavior/example paths differ at checked candidate 9644639, affecting 29 of 48 operation rows: `examples/rest/073/v2/filesystem/Resource/restore.py`; `references/rest/v2/filesystem/Folder.md`; `references/rest/v2/filesystem/Project.md`; `references/rest/v2/filesystem/Resource.md`; `references/rest/v2/third_party_applications/ThirdPartyApplication.md`; `references/rest/v2/third_party_applications/Version.md`. Four cited contract pages also differ: `references/rest/contracts/v2/audit/LogFile/content.md`; `references/rest/contracts/v2/filesystem/Resource/restore.md`; `references/rest/contracts/v2/filesystem/ResourceRole/add.md`; `references/rest/contracts/v2/filesystem/ResourceRole/remove.md`. These are exact Git byte comparisons against QA stage; 48 staged cited page hashes match frozen packet. No final release candidate is asserted.

## Evidence
TESTEXEC-067 Closed and synthetic v12 independent semantic result SHA-256 `b6e743366b60d2ae24be1e442366d624b54cdbaedac2baa7af909353c04aea7e` gives 493/493 row and 2,958/2,958 dimension PASS only for stage candidate 55926d6. Checked register retains 48 independent QA pending rows. DEV-STORY-093 owns integrated 425 REST acceptance; DEV-065 harness scope excludes register edits. DEV-STORY-073 comment `20261204-182242-@qa-engineer` details archive route.

## Decision needed
Specify exact candidate SHA and required delta classification/retest for 29 affected operation rows, four contract pages and any shared navigation/model facts; name QA and independent reviewer evidence required for unchanged rows to carry. State whether TESTEXEC-064 covers this retest or a new scoped QA ticket is required. Preserve TESTEXEC-067 Closed history and no live tenant/425 publication claim.

## Answer

Architect ruling: comment 20261204-183044-@architect. Correct and independently review the changed candidate first. Review 32 directly affected operations; verify unchanged rows by exact asset and dependency hashes. Run fresh isolated 48-operation reader checks on a final immutable skills SHA through TESTEXEC-064. Keep TESTEXEC-067 history and Resource.restore uncertainty intact. No register promotion or 425-operation publication follows from this answer.

## Acceptance criteria

- [x] Direct changed-operation review and unchanged-row reuse boundary stated.
- [x] Final-candidate QA, source review, reviewer roles and execution ticket named.
- [x] Historical evidence and pending promotion limits preserved.

## Related documentation

- `.ept/docs/document_index.md`: BA-DES-015 and SA-DES-014.
- DEV-STORY-073 QA handoff 20261204-182242-@qa-engineer and TESTEXEC-064.
