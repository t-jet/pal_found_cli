Subject: 2026-12-05 durable inventory regression test
Created: 2026-12-05T13:14:27
Updated: 2026-12-05T13:14:27
---
## Durable regression test

Local skills commit b01558e58027bb8f18ba27f0b73e688ebe07c06d, parent inventory commit 540d2ea41794d629b2de30267240252b8b0f6930. Created only tests/test_offline_url_inventory.py, SHA-256 5e12d96f66d5293068a3ac9271fb133707b94b6c9712b44e907303cce1c22d22. The test scans exact Git-tracked Markdown using the QA raw-token/fence policy and portable component ordering, compares every token path/line/context/skill as a Counter, and recomputes documented path:hex and scanner path-NUL-raw-digest tree hashes. It does not hardcode 4024 files or 221 URLs.

Verification: four focused pytest tests passed; Ruff passed; staged git diff --check passed; worktree clean. The test itself rejects three changed candidate contents: new URL, removed URL and changed URL context. Existing public nonblocking URL gate still fails as expected while 18 rows are unreviewed. QA comment 20261205-131231 independently cleared 16 URL dependencies for triage only and held two DevModeSettingsV2 GitHub manifest links. Audit dispositions await Developer encoding and independent review. BUG-SUB-106 remains In Progress; no source or reader acceptance.
