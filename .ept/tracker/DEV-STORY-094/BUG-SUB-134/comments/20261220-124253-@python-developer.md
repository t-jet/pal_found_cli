Subject: Scoped guard fix ready for independent review
Created: 2026-12-20T12:42:53
Updated: 2026-12-20T12:42:53
---
## Candidate
- Isolated commit 6d940ec7b34a3c0f8f2a842d51295cc3cfa36554, parent 46aa9b9d178a93b7250f4eefabcd852a88c4cd12; only tests/test_offline_skill_gate.py changed. T38 guide Git blob remains 87d895c59b05f3f0f44c9759814cf70f9e8a2e26.
- Guard now matches installation or copy verbs when same line targets skill, bundle, SKILL.md, repository or .agents/skills. It allows Task Runner Foundry dependency sentence and application npm install; rejects skill installation/copy prose and a bundle pip command.
## Verification
- Original selector: 1 FAIL on base, exact T38 file and bare install pattern. Fixed selector plus new control: 2 PASS. Full focused file: 10 PASS. `ruff check tests/test_offline_skill_gate.py`: PASS. `git diff --check`: PASS. Worktree clean. Full integrated suite awaits BUG-SUB-133 audit correction.
## OWASP self-review
- Test-only content regex. No network, subprocess, secrets, access control, serialization, or production runtime change. Guard rejects actual bundle instructions in positive negative controls. Remaining risk is novel wording beyond bounded pattern; independent reviewer should inspect it.
- Request independent QA and Architect/Tech Lead review of exact commit before BUG resolution and integration.
