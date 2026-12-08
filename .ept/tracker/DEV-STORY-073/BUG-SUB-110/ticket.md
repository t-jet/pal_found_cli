---
id: BUG-SUB-110
type: bug_subtask
title: REST073 ten integrated guide and contract paths regress from reviewed QA stage
status: In Progress
created: 2026-12-05
updated: 2026-12-05
priority: High
assignee: python-developer
reporter: qa-engineer
component: skills
---

## Defect
Severity: High. Affected version: diagnostic skills commit 964463908f4cd1d9e6b43c270c149c4c6cfff7ce versus reviewed synthetic QA stage 55926d6c752c3b69b7481946ca518991347f6028; pinned SDK 1.101.0 source commit 168d51910570b6966afa2320333ab36f6a3f7ccf.

## Reproduction
From parent repository run git -C pal_found_cli_skills diff --name-only 55926d6c752c3b69b7481946ca518991347f6028 964463908f4cd1d9e6b43c270c149c4c6cfff7ce -- .agents/skills/pal-found-dev/examples/rest/073 .agents/skills/pal-found-dev/references/rest/v2/filesystem .agents/skills/pal-found-dev/references/rest/v2/third_party_applications .agents/skills/pal-found-dev/references/rest/contracts/v2/audit/LogFile/content.md .agents/skills/pal-found-dev/references/rest/contracts/v2/filesystem/Resource/restore.md .agents/skills/pal-found-dev/references/rest/contracts/v2/filesystem/ResourceRole/add.md .agents/skills/pal-found-dev/references/rest/contracts/v2/filesystem/ResourceRole/remove.md. Exact output: ten paths: examples/rest/073/v2/filesystem/Resource/restore.py; references/rest/v2/filesystem/{Folder,Project,Resource}.md; references/rest/v2/third_party_applications/{ThirdPartyApplication,Version}.md; contracts/v2/audit/LogFile/content.md; contracts/v2/filesystem/Resource/restore.md; contracts/v2/filesystem/ResourceRole/{add,remove}.md, all under the distributed skill. QUESTION-233 comment 20261204-183044-@architect classifies the substantive regressions.

## Expected
Integration retains or corrects reviewed source-grounded exact-RID pre/post restore checks, bounded no-replay recovery, explicit SDK conflict, Version model fields and authored LogFile/ResourceRole purpose. Five changed behavior pages and restore example cover 29 IDs; three contract paths add LogFile.content and ResourceRole.add/remove, totaling 32 distinct directly affected IDs. All changed claims, transitive links and runnable examples receive independent source/semantic review and fixture regression on one immutable final candidate. Sixteen unchanged direct IDs require hash-bound continuity proof.

## Actual
Diagnostic 9644639 loses restore exact-RID recovery and contract disagreement; Resource.md asserts active no-op, Version.md claims absent response fields, LogFile.content and both ResourceRole contracts lose purpose. QA PASS at 55926d6 cannot carry to changed bytes. Resource.restore source status remains UNCERTAIN; Project Owner Q234 option 3 is limited to NOT_TRASHED and needs revised BA/SA/QA approval.

## Acceptance criteria
- [ ] Domain content Developer corrects six owned behavior/example paths under DEV-STORY-073 and preserves prior reviewed QA stage. Core DEV-STORY-069 owns four generated structural contract paths through BUG-SUB-111; retain all ten paths in the Q233 combined delta review.
- [ ] Author plus independent source reviewer classify 32 direct IDs and changed shared dependencies, bind SDK 1.101.0 and exact final path hashes, and rerun affected example/fixture checks; prove continuity for remaining 16.
- [ ] Domain Resource.restore guide/example and Core069 generated contract state exact residual uncertainty only after Q234 revised design approval; no invented active no-op or live behavior.
- [ ] QA executes final candidate TESTEXEC-064 with fresh guarded reader and Tech Lead review before any formal 48-row manifest/register PASS.

References: QUESTION-233 Architect ruling, QUESTION-232/234, TESTEXEC-067 historical PASS, TESTEXEC-064 final acceptance, BUG-SUB-109 archive handoff. No final candidate or QA PASS asserted.
