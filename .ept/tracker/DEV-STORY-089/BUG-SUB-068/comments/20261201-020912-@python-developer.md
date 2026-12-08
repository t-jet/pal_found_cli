Subject: Reviewer runtime mutation finding corrected
Created: 2026-12-01T02:09:12
Updated: 2026-12-01T02:09:12
---
## 2026-12-01 correction
- Tech Lead reproduced a bound-helper write through the native host after startup SHA check (review comments 20261201-020758 and TESTEXEC-083 20261201-020806). Root cause: native guard allowed the helper path but did not reject audit open write flags.
- Added write-flag denial for every workspace reader input except the designated observation output. Added reader-time write attempts against the bound helper to both native and annex synthetic host controls; both fail and the helper hash remains unchanged.
- New flow manifest SHA-256 3ad12037874e4a2cdd576684038c0bbcf6f3d4d2412e4a01782a1523f2d21bbe supersedes be5d4d11. Native host SHA-256 daf6ee036a14e4e7c937cc181d523d3385337e8dc5ed542d7c9132e12b74ecc6; other core hashes unchanged. Revision 7 preflight exit 0; frozen inventory and host controls exit 0; gate controls 2 positive and 228 malformed rejected, exit 0. No formal collect or reader mutation. Independent rereview pending.
