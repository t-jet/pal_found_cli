Subject: Contract hash continuity plan and current verifier gap
Created: 2026-11-30T16:08:37
Updated: 2026-11-30T16:08:37
---
## Contract continuity implementation plan
- Preserve DEV-065 tip 20731c4 and all eight immutable formal reports in isolated worktree. Current formal adapter validates historical report/case hashes and current behavior/example blobs but never current contract-page hashes.
- Derive canonical path and accepted SHA for all 261 rows from bound formal summaries or case manifests, cross-check frozen register and historical a21a3be blobs, then compare current candidate Git blobs.
- Reject changed contract bytes unless a one-to-one Git-bound supplement proves exact old/new hashes, unchanged source and assets, distinct QA roles, observed logs, independent approval and isolated reader result. Keep new Governance cases outside historical supplement path.
- Add positive synthetic and mutation controls. Verify old a21/207 candidate passes, corrected contract candidate 13e5638 fails pending real supplements. Commit only adapter and focused tests; request independent Tech Lead review.
