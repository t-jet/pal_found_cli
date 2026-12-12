Subject: Narrow guide correction committed for independent review
Created: 2026-12-12T16:54:24
Updated: 2026-12-12T16:54:24
---
## Fix and root cause
Current git.md described only a configured no-rejections example. Official branch-settings source SHA 90e42725 also defines group-only approval: another member approval can supersede a rejection unless Require no rejections applies. Commit 875a4c02e329cc76e6165650d8ec262a10ee02e8 on 7c9661f adds this conditional rule and repeats repository-access prerequisite. Only .agents/skills/pal-found-dev/references/branching/git.md changed; new SHA-256 8F4DFD5B248374142461090DF4F5987F90F287FB810BF7166491602070461DA3. Worktree clean, five insertions.

## Verification
Branching synthetic fixture passed (four scenarios). Standalone copied-skill local-link pytest passed (1 test, 18.10s) using parent .ept/tmp basetemp. First pytest setup attempt failed because nested worktree .ept/tmp path did not exist; rerun with existing parent .ept/tmp passed. Git diff --check passed; guide 72 lines. OWASP review: prose-only change; no code, credentials, network dispatch or access-control behavior changed. Required reviewer access remains explicit.

## Handoff
Request independent Architect or Tech Lead exact-byte/source review and QA T27 readback. BUG106 owner retains audit JSON; T27 packet and reader remain held. No reader score, G2/G5/G7, operation or release credit.
