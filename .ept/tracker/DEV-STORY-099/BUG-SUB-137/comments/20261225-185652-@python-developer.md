Subject: Synthetic recovery assertions added
Created: 2026-12-25T18:56:52
Updated: 2026-12-25T18:56:52
---
## Isolated correction
- Candidate c73d8f2799088d0fc7fe3055bc9edd0f01c8e6bc descends from 11d4d4e8. Ten test lines added only to test_recovery.py. The real CLI synthetic fixture now reads back both QA children as Closed, DEVOPS child as Canceled, and an unrelated DEV-STORY as New after both restore sequences. Original tests and live records remain unchanged.
- Focused test_recovery.py: 38 passed, exit 0. Full tracker tests: 489 passed, exit 0. CRLF-aware git diff check: exit 0. Git worktree clean. Full test ran before formatting one unchanged statement; formatting changed no assertion or behavior.
- Independent Tech Lead and QA must review exact successor c73d8f27 before publication or live recovery. No DEV-STORY-099 or QUESTION-256 status/link mutation.
