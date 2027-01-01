Subject: Isolated recovery candidate and verification
Created: 2027-01-01T21:42:07
Updated: 2027-01-01T21:42:07
---
## Candidate
Commit a101797f2fbe1343a9fbb07fbfaf01733b3a7749 on codex/bug139-recovery, based on merged parent 9d12305a. Five scoped files: tracker recovery/parser/CLI, focused tests and CLI reference. Adds one-use recover-closed-question-stage for the exact Q256 Closed, BUG137 Closed, BUG139 In Progress and DEVOPS056 Canceled state. Requires distinct Tech Lead and QA comments with structured Verdict: PASS and the invoked clean Git commit SHA. Rechecks review bytes, history, children, links and engine before changing only DEV099 Resolved to Deployment.

## Verification
Isolated real CLI positive and repeat denial; changed-state, changed-review, engine and intervening-edit negative controls. Tracker suite 532 passed in 49.66 s. Ruff passed. CRLF-aware git diff check passed; worktree clean. Host emitted existing requests/pytest-asyncio warnings, no test failure.

## Security self-review
No network calls, credentials, data exposure or new privilege path. Comment IDs restricted to role-specific filename pattern; two reviewer identities and same commit required. Atomic status write preserves ticket body and child/link records. The CLI's existing role model trusts the supplied author; use the exact audited merged worktree for live commands. Independent Tech Lead and QA review, then user-merged PR and exact merged readback remain required before any live recovery. No production claim.
