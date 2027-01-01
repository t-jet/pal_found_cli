Subject: Historical a12 one-use runtime release check
Created: 2027-01-01T22:42:51
Updated: 2027-01-01T22:42:51
---
## Historical release check
I ran the original `test_recover_resolved_stage_real_cli_on_isolated_tracker` positive and repeat-denial pair outside the BUG140 routine suite in clean parent a12cfcb407f964d79fa4375e73c6746e8f7685d7 worktree `.ept/tmp/bug139_pr25_merged_readback`. Command: `D:/app/Python/python.exe -B -m pytest .ept/tools/tracker/tests/test_recovery.py -q -k recover_resolved_stage_real_cli_on_isolated_tracker --tb=short`. Exit 0: 2 passed, 79 deselected in 9.88 s. Exact historical automations.py SHA-256 FBB3CBB359CEA8D18AA44D176A49C4E382E7AEED1E28390E82DD4302ABD16BEC; worktree clean. This is historical code verification only. Current successor routine test separately confirms real CLI exit 2 with unchanged isolated tracker bytes; in-process positive tests are logic-only. No live tracker status/link mutation.
