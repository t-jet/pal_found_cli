---
id: BUG-SUB-112
type: bug_subtask
title: Core REST renderer drops fourteen source-silent purpose contracts
status: Closed
created: 2026-12-05
updated: 2026-12-05
priority: High
assignee: python-developer
reporter: qa-engineer
component: skills
time_spent_hours: 0.1
---

## Defect
High severity. At skills a648a7b0c5abfbac5bfb3ccf90e02a9cf153f105, 14 generated primary v2 REST contracts have blank Purpose and parameter meaning sections. Reviewed synthetic stage 55926d6c752c3b69b7481946ca518991347f6028 had source-grounded text at same paths. SDK 1.101.0 source is 168d51910570b6966afa2320333ab36f6a3f7ccf. This is separate from BUG-SUB-111 three-page repair and belongs to DEV-STORY-069 renderer.

## Reproduction and evidence
Run python .ept/tmp/bug111_wider_audit.py from repository root with isolated Core069 worktree present. Read-only result .ept/tmp/bug111_wider_audit.json SHA-256 9f71b7d7a23ac6862e0fdcf754c9a6339e7dc153bb7efc05f56814decac5026e lists exact 14 IDs and paths. For each, compare git -C pal_found_cli_skills show a648a7b:.agents/skills/pal-found-dev/<listed path> with git show 55926d6 at same path. QA independently checked all 14: current Purpose blank, stage Purpose substantive. Diagnostic asserts current and stage register source_sha256/doc_sha256 equality for each row. No tenant execution.

## Affected operations
Admin: GroupMember.add/remove; MarkingMember.add/remove; User.get_current/profile_picture. Language Models: AnthropicModel.messages; OpenAiModel.embeddings. Orchestration: Build.create; Schedule.get_affected_resources/pause/run/unpause; ScheduleVersion.schedule. Exact paths in bound JSON.

## Expected versus actual
DEV-STORY-069 and SA-DES-014 section 2.2 require source-grounded purpose and parameter meaning for every operation. Current renderer lost 14 of 17 historical source-silent fallback notes. All 14 current pages omit their reviewed purpose text. TESTEXEC-063 remains In Progress.

## Acceptance criteria
- Developer restores source-grounded fallback notes and regenerates only Core069-owned contracts; record complete changed-file inventory.
- Focused tests reject blank Purpose for all 14. Two clean seeded renders yield identical page hashes and 425 operation identities.
- Independent Tech Lead/source reviewer checks each exact page against SDK source and approved stage or records justified correction. QA reruns all 14 and current-candidate structural gate.
- Historical BUG-SUB-047/048 stay archived. BUG-SUB-111 remains separate. No G7 or 425-operation claim before final verification.

Related: TESTEXEC-063, BUG-SUB-047, BUG-SUB-048, BUG-SUB-111.
