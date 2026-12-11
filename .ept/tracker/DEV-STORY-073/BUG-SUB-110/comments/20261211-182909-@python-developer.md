Subject: Exact 938780e domain-byte and fixture recheck
Created: 2026-12-11T18:29:09
Updated: 2026-12-11T18:29:09
---
## Current-candidate recheck, 2026-12-11

- On immutable skills commit 938780e0703da48fc6dc0a2bb0ea4bc69df3fce1, all six DEV-STORY-073-owned behavior/example files match frozen reviewed TESTEXEC-067 stage 55926d6c752c3b69b7481946ca518991347f6028 byte-for-byte. Git diff --name-status for the six paths is empty. The prior correction 0f11e80 is already reviewed in comments 20261205-153721, 153722 and 153924; no new six-path edit is justified.
- Clean detached candidate worktree under .ept/tmp ran tests/test_offline_rest_073.py, tests/test_offline_rest_073_restore.py and tests/test_offline_rest_073_semantics.py with pinned SDK 1.101.0 overlay: 1911 passed in 17.75 seconds, exit 0. Worktree remained clean.
- Approved Q234 design at parent commit 1fb0749 requires exact-RID pre-read and no restore request for NOT_TRASHED, with uncertain server response/effect stated. Current Resource.md and restore.py retain this local decision and do not claim a guaranteed server no-op.
- Resource.restore Core contract also matches frozen stage. Three other Core069 generated contracts, LogFile.content and ResourceRole.add/remove, differ from stage and belong closed BUG-SUB-111 source/review scope. Q233 final-candidate 32-ID review, 16-ID continuity, Q225 reader controls and TESTEXEC-064 fresh 48-case QA remain pending. No formal 48-row manifest/register promotion or G7 PASS. BUG-SUB-110 stays In Progress; no files changed in this recheck.
