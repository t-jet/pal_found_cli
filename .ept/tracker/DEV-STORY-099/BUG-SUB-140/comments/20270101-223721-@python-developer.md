Subject: Successor candidate closes active-child gap
Created: 2027-01-01T22:37:21
Updated: 2027-01-01T22:37:21
---
## Corrected candidate
`5730c0c897d0b1e8f82ac3e3186795c3dc3763f3` supersedes 9575ac5. The reviewed supersession path now checks every applicable non-DevOps child: active TESTEXEC or BUG-SUB denies Deployment to Resolved; Question children must be terminal. Ordinary all-Closed path remains unchanged.
## Verification
Focused automation 62 passed, including actual AT-1 active-child negatives. Full tracker suite 549 passed. Public get status-context and type-info amended DoD parity checked; historical recovery digest unchanged. CRLF-aware diff --check passed; clean isolated worktree. Independent Architect, Tech Lead and QA verdicts pending. No live DEV099 stage/link write.
