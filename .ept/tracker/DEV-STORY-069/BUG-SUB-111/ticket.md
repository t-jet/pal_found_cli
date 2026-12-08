---
id: BUG-SUB-111
type: bug_subtask
title: Core REST renderer regresses four Governance structural contracts
status: Closed
created: 2026-12-05
updated: 2026-12-05
priority: High
assignee: python-developer
reporter: qa-engineer
component: skills
time_spent_hours: 0.28
---

## Defect
Severity: High. Affected version: diagnostic skills commit 964463908f4cd1d9e6b43c270c149c4c6cfff7ce versus reviewed REST073 synthetic QA stage 55926d6c752c3b69b7481946ca518991347f6028; SDK 1.101.0 source commit 168d51910570b6966afa2320333ab36f6a3f7ccf. DEV-STORY-069 owns generated structural contracts and renderer under indexed FEATURE-015 REST authoring contract.

## Reproduction
From parent repository run git -C pal_found_cli_skills diff --name-only 55926d6c752c3b69b7481946ca518991347f6028 964463908f4cd1d9e6b43c270c149c4c6cfff7ce -- .agents/skills/pal-found-dev/references/rest/contracts/v2/audit/LogFile/content.md .agents/skills/pal-found-dev/references/rest/contracts/v2/filesystem/Resource/restore.md .agents/skills/pal-found-dev/references/rest/contracts/v2/filesystem/ResourceRole/add.md .agents/skills/pal-found-dev/references/rest/contracts/v2/filesystem/ResourceRole/remove.md. All four paths differ. Compare each page and its renderer inputs against pinned SDK, then rerender in two clean seeded roots. QUESTION-233 comment 20261204-183044-@architect reports substantive losses; prior BUG-SUB-048 purpose fix is Closed historical evidence.

## Expected
Generated LogFile.content and ResourceRole.add/remove contracts keep source-grounded purpose and parameter meaning; Resource.restore contract states the SDK docstring/declared-error disagreement without inventing NOT_TRASHED behavior. Renderer and source mapping deterministically regenerate corrected pages. Three contract-only IDs join 29 behavior/example IDs under QUESTION-233 for 32 direct IDs needing independent change review. Resource.restore remains UNCERTAIN until Q234 limited variance design is approved.

## Actual
Diagnostic commit loses authored LogFile/ResourceRole purpose and Resource.restore SDK conflict. Copying corrected generated Markdown alone would allow recurrence on rerender. TESTEXEC-067 PASS on 55926d6 cannot validate these changed bytes.

## Acceptance criteria
- [ ] Core069 Developer corrects renderer/source mapping and regenerates only four owned contract pages with stable deterministic output, preserving SDK signatures, declared errors and source identity.
- [ ] Focused renderer regression tests cover purpose and explicit restore conflict; two clean seeded renders yield identical page hashes and 425 operation identities.
- [ ] Independent Tech Lead and source reviewer compare exact diff, four page hashes and affected operation semantics; QA verifies regression and Q233 32-ID review boundary.
- [ ] No formal QA PASS, Resource.restore source acceptance or 48-row register promotion before Q234 design review and final candidate TESTEXEC-064.

References: DEV-STORY-069 core ownership, BUG-SUB-048 historical purpose fix, BUG-SUB-110 six domain-owned paths, BUG-SUB-109 archive, QUESTION-233/234 and TESTEXEC-064. No product file changed by QA.
