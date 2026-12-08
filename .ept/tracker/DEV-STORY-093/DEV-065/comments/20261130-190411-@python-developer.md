Subject: Restore staged example import path per case
Created: 2026-11-30T19:04:11
Updated: 2026-11-30T19:04:11
---
## Runner follow-up
- Commit 3774491, parent 987d437, in clean isolated .ept/tmp/dev065_followup. Modified only runner.py and test_offline_rest_acceptance_guards.py. Some distributed examples prepend their common helper path. Runner now snapshots and restores sys.path around each case, preventing a prior example directory from remaining visible to the next case.
- Two focused tests passed: full 421-script registered fixture run and a two-script contamination control. Ruff, py_compile and git diff --check passed. Pinned SDK 1.101.0 and PyArrow 23.0.0. Existing dependency/pytest-asyncio warnings were not suppressed.
- No network allowance, credential or shell evaluation added. DEV-065 remains In Progress pending formal QA and reader isolation.
