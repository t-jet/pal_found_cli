Subject: 2026-11-30 reproduction, root cause and bounded plan
Created: 2026-11-30T15:23:31
Updated: 2026-11-30T15:23:31
---
## Evidence and plan
- Pinned `2fe1438` focused audit tests exit 1, 2 failures. Guides changed in earlier branch/security corrections while four audit file hashes, line counts and 11 URL positions remained old; Developer Console URL at current line 131 was not registered. Static metadata defect, no runtime log.
- Reconcile current exact bytes and URL contexts in isolated worktree. Preserve historical PASS evidence under review_history, keep current changed bytes UNCERTAIN until independent reviewer. Add missing URL with optional local disposition. Verify both focused tests and source/link positions. No guide edit, tenant claim or release signoff.
