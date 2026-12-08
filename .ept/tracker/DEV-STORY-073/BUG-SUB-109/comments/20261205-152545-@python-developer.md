Subject: Developer reproduction and archive plan
Created: 2026-12-05T15:25:45
Updated: 2026-12-05T15:25:45
---
## Reproduction, 2026-12-05
At skills commit 964463908f4cd1d9e6b43c270c149c4c6cfff7ce, Git tree has zero paths under maintainer/evidence/rest073 or the formal 073 acceptance manifest. QA register has 48 pending operation rows per ticket and TESTEXEC-067 closure. Local frozen aggregate and public observation bytes rehash to 59551083f60567889ef3d14e535a9e10d0e06a1ddb0f96585ab250f63b2ef25f and 24448e7ed1334f8c491c347f0ba4a11b079c88307289f482e96416b8a2d303c6. Environment: Windows PowerShell, synthetic current-host QA, SDK 1.101.0 source 168d51910570b6966afa2320333ab36f6a3f7ccf, frozen stage 55926d6c752c3b69b7481946ca518991347f6028. Expected: hash-bound durable evidence outside distributed skill. Actual: no archive at checked commit. Root cause: closed synthetic QA outputs remain in temporary stage; publication evidence integration has not run.
## Plan
Inventory the frozen QA files and original failures; copy exact bytes into isolated skills worktree under maintainer/evidence/rest073; verify every original/archived SHA-256, 868 trace inventory, partition IDs and synthetic/source boundaries; commit scoped archive and request independent review. Defer formal PASS manifest and register edits pending Q234 design and TESTEXEC-064 final candidate retest.
