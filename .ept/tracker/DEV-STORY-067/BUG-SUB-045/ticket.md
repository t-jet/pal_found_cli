---
id: BUG-SUB-045
type: bug_subtask
title: Branch integration guide adds SDK installation directions despite approved prose boundary
status: Closed
created: 2026-11-30
updated: 2026-11-30
priority: Medium
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.45
---

# Branch integration guide adds installation directions

## Severity and affected version
Medium. Present at skills candidates a5a5d4bd0f990095e5b8aad639cd9590e1d13e26 and f41a8e632be25f7c4dbb0a7e9b6c99ca65e018e9; introduced by prior OSDK guide correction 8b97ad0/fa197ed. Static prose review; no runtime exit code.

## Reproduction
Inspect `.agents/skills/pal-found-dev/references/branching/integrations.md` lines 31, 55 and 122. Run `git diff d4bda7e f41a8e6 -- .agents/skills/pal-found-dev/references/branching/integrations.md`. Added text directs `osdk branch sync` in `postinstall` and `npm install` in procedure/recovery. The pinned automated distributed-skill copy-direction test passes, exposing a policy coverage gap.

## Expected and actual
BA-DES-015 section 1/BD-015-11 and SA-DES-014 verification prohibit new installation prose in distributed `pal-found-dev`. They allow declarations of preprovisioned package/tool versions. Guide now gives user-facing installation steps. Supported OSDK branch guidance from closed BUG-SUB-038 must remain accurate.

## Acceptance criteria
- [ ] Preserve supported OSDK branch setup/version facts as prerequisites or authorized provisioning checks.
- [ ] Remove new user-facing installation directions without regressing BUG-SUB-038.
- [ ] Add a focused policy regression and rerun branch/security and distributed-skill tests.

## References
DEV-STORY-067 owns guide. TESTEXEC-072 linked; still Blocked by QUESTION-203. This is static policy triage, not formal blind reader execution.
